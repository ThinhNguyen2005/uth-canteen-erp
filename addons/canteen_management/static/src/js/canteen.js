"use strict";

const errorBox = document.getElementById("canteen-error");
const menu = document.getElementById("canteen-menu");
const queue = document.getElementById("canteen-queue");

async function send(url, data) {
    const response = await fetch(url, {method: "POST", body: data});
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.message || "Yêu cầu chưa thực hiện được.");
    }
    return result;
}

if (menu) {
    menu.addEventListener("submit", async (event) => {
        event.preventDefault();
        const button = event.submitter;
        const cart = [];
        for (const dish of menu.querySelectorAll("[data-product]:not(.sold-out)")) {
            const qty = Number(dish.querySelector("[type=number]").value);
            if (qty > 0) {
                cart.push({
                    product_id: Number(dish.dataset.product),
                    qty,
                    expected_price_unit: Number(dish.dataset.price),
                    customer_note: dish.querySelector("[type=text]").value,
                });
            }
        }
        const data = new FormData(menu);
        data.set("cart", JSON.stringify(cart));
        errorBox.textContent = "";
        button.disabled = true;
        try {
            const result = await send(menu.action, data);
            window.location.assign(result.tracking_url);
        } catch (error) {
            errorBox.textContent = error.message || "Không gửi được đơn. Vui lòng thử lại.";
            button.disabled = false;
        }
    });
}

if (queue) {
    const stages = {received: "Chờ nấu", preparing: "Đang nấu", ready: "Sẵn sàng giao"};
    const bell = document.getElementById("canteen-bell");
    const csrf = document.getElementById("canteen-kitchen-csrf").value;
    let sound;
    let known = null;
    let snapshot = "";
    let busy = false;

    bell.addEventListener("click", async () => {
        sound ??= new AudioContext();
        await sound.resume();
        bell.disabled = true;
        bell.textContent = "Chuông đang bật";
    });

    function beep() {
        if (sound?.state === "running") {
            const oscillator = sound.createOscillator();
            const volume = sound.createGain();
            volume.gain.value = 0.10;
            oscillator.frequency.value = 660;
            oscillator.connect(volume).connect(sound.destination);
            oscillator.start();
            oscillator.stop(sound.currentTime + 0.24);
        }
    }

    const element = (tag, text) => {
        const node = document.createElement(tag);
        node.textContent = text;
        return node;
    };

    function draw(tickets) {
        const columns = {};
        for (const [state, label] of Object.entries(stages)) {
            const column = element("section", "");
            column.append(element("h2", label));
            columns[state] = column;
        }
        for (const ticket of tickets) {
            const card = element("article", "");
            card.append(element("strong", ticket.reference + " · " + ticket.location));
            const lines = element("ul", "");
            for (const [name, qty, note] of ticket.lines) {
                lines.append(element("li", qty + " × " + name + (note ? " (" + note + ")" : "")));
            }
            card.append(lines);
            for (const [state, label] of Object.entries(ticket.actions)) {
                const button = element("button", label);
                button.addEventListener("click", async () => {
                    button.disabled = true;
                    errorBox.textContent = "";
                    try {
                        await send("/canteen/kitchen/advance", new URLSearchParams({
                            csrf_token: csrf, order_id: ticket.id, state,
                        }));
                        await refresh();
                    } catch (error) {
                        errorBox.textContent = error.message;
                        button.disabled = false;
                    }
                });
                card.append(button);
            }
            columns[ticket.state].append(card);
        }
        queue.replaceChildren(...Object.values(columns));
    }

    async function refresh() {
        if (busy) {
            return;
        }
        busy = true;
        try {
            const response = await fetch("/canteen/kitchen/queue", {cache: "no-store"});
            if (!response.ok) {
                throw new Error("Không tải được danh sách đơn.");
            }
            const tickets = await response.json();
            if (known && tickets.some(ticket => ticket.state === "received" && !known.has(ticket.id))) {
                beep();
            }
            known = new Set(tickets.map(ticket => ticket.id));
            const next = JSON.stringify(tickets);
            if (snapshot !== next) {
                draw(tickets);
                snapshot = next;
            }
        } catch (error) {
            errorBox.textContent = error.message;
        } finally {
            busy = false;
        }
    }

    refresh();
    window.setInterval(refresh, 5000);
}

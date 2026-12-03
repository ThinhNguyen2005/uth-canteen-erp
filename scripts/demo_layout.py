import ast


def table_box(record):
    """Read the native Odoo POS floor-plan shape used by the demo dataset."""
    layout = ast.literal_eval(record.find("./field[@name='floor_plan_layout']").get("eval"))
    return {
        "id": record.get("id"),
        "floor": record.find("./field[@name='floor_id']").get("ref"),
        "h": float(layout["left"]), "v": float(layout["top"]),
        "w": float(layout["width"]), "len": float(layout["height"]),
    }

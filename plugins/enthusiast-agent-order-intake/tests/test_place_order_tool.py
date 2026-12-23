from types import SimpleNamespace

import pytest
from enthusiast_agent_order_intake.tools import PlaceOrderTool
from enthusiast_domain_common.evaluation import ECommerceConnectorMock
from suvereo_common.agentic_execution import ToolScratchpad

CATALOG = [
    {"sku": "KTL-ELC", "name": "Electric Kettle"},
    {"sku": "SUG-CUB", "name": "Sugar Cubes"},
]


@pytest.mark.parametrize(
    "product_ids, quantities",
    [
        ("KTL-ELC,SUG-CUB", "2,10"),
        ("KTL-ELC, SUG-CUB", "2, 10"),
    ],
    ids=["comma", "comma and space"],
)
def test_places_an_order_for_every_listed_product(product_ids, quantities):
    connector = ECommerceConnectorMock(data={"catalog": CATALOG})
    injector = SimpleNamespace(ecommerce_platform_connector=connector, tool_scratchpad=ToolScratchpad())
    tool = PlaceOrderTool(data_set_id=1, llm=None, injector=injector)

    result = tool.run(product_ids=product_ids, quantities=quantities)

    assert result == "Order placed successfully, url: https://shop.example/admin/orders/ORD-1"
    assert connector.orders["ORD-1"]["items"] == [("KTL-ELC", 2), ("SUG-CUB", 10)]
    assert injector.tool_scratchpad.read(PlaceOrderTool.NAME)["success"] is True

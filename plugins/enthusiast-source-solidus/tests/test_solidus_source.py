import pytest
from enthusiast_source_solidus import SolidusProductSource


def _solidus_product(**overrides):
    """Return a product shaped like the items of Solidus' GET /api/products."""
    return {
        "id": 1,
        "name": "Solidus T-Shirt",
        "description": "Cotton T-shirt",
        "price": "19.99",
        "slug": "solidus-t-shirt",
        "master": {"id": 1, "sku": "SOL-001"},
        "product_properties": [{"id": 1, "property_id": 1, "value": "Cotton", "property_name": "Material"}],
        "classifications": [],
        **overrides,
    }


def _classification(taxon_id, name, position=1):
    return {
        "taxon_id": taxon_id,
        "position": position,
        "taxon": {"id": taxon_id, "name": name, "pretty_name": f"Categories -> {name}", "taxons": []},
    }


@pytest.mark.parametrize(
    "classifications, expected",
    [
        ([_classification(3, "T-Shirts"), _classification(7, "Solidus")], "['T-Shirts', 'Solidus']"),
        ([], "[]"),
    ],
)
def test_categories_come_from_the_product_taxons(classifications, expected):
    product = SolidusProductSource().get_product(_solidus_product(classifications=classifications))

    assert product.categories == expected

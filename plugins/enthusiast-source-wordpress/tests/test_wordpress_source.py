from unittest.mock import Mock, patch

import pytest
from enthusiast_source_wordpress import WordpressDocumentSource


@pytest.mark.parametrize(
    "base_url, expected",
    [
        ("https://example.com", "https://example.com/wp-json/wp/v2/posts"),
        ("https://example.com/", "https://example.com/wp-json/wp/v2/posts"),
        ("https://example.com/blog", "https://example.com/blog/wp-json/wp/v2/posts"),
        ("https://example.com/blog/", "https://example.com/blog/wp-json/wp/v2/posts"),
    ],
)
def test_fetch_requests_posts_below_the_base_url(base_url, expected):
    source = WordpressDocumentSource()
    source.set_runtime_arguments({"configuration_args": {"base_url": base_url}})
    response = Mock(headers={"Link": f'<{base_url}/wp-json/>; rel="https://api.w.org/"'})
    response.json.return_value = []

    with patch("requests.Session.get", return_value=response) as get:
        source.fetch()

    get.assert_called_once_with(expected)

import pytest

from textkit import slugify


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello World", "hello-world"),
        ("  Café  au lait ", "cafe-au-lait"),
        ("Ray 2.61 / KubeRay!", "ray-2-61-kuberay"),
        ("", ""),
    ],
)
def test_slugify(text, expected):
    assert slugify(text) == expected

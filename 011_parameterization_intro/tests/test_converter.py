import pytest
from src._011_parameterization_intro.converter import ConversionGraph, Quantity


@pytest.fixture(scope="session", params=["bfs", "dfs"])
def unit_registry(request):
    unit_registry = ConversionGraph(search_algo=request.param)

    unit_registry.add_unit("m", "length")
    unit_registry.add_unit("cm", "length")
    unit_registry.add_unit("mm", "length")
    unit_registry.add_unit("mi", "length")
    unit_registry.add_unit("km", "length")

    unit_registry.add_linear("m", "cm", scale=100.0)
    unit_registry.add_linear("cm", "mm", scale=10.0)
    unit_registry.add_linear("mi", "km", scale=1.60934)

    return unit_registry


# @pytest.fixture(
#     params=[
#         ("m", 1, "mm", 1000.0),
#         ("m", 0.5, "mm", 500.0),
#         ("m", 5000, "mm", 5000000.0),
#     ],
#     ids=lambda p: f"{p[0]}_{p[1]}_{p[2]}_{p[3]}",
# )
# def conversion_case(request):
#     return request.param


@pytest.fixture()
def convert_value(unit_registry):
    def _convert(from_value, from_unit, to_unit) -> float:
        from_quantity = Quantity(from_value, from_unit)
        to_quantity = unit_registry.convert(from_quantity, to_unit)
        return to_quantity.value

    return _convert


def pytest_generate_tests(metafunc):
    if "test_conversions_calculation_combined" == metafunc.function.__name__:
        metafunc.parametrize(
            "from_unit, from_value, to_unit, expected_value",
            [
                ("m", 1, "mm", 1000.0),
                ("m", 0.5, "mm", 500.0),
                ("m", 5000, "mm", 5000000.0),
            ],
        )


# @pytest.mark.parametrize(
#     "from_unit, from_value, to_unit, expected_value",
#     [
#         ("m", 1, "mm", 1000.0),
#         ("m", 0.5, "mm", 500.0),
#         ("m", 5000, "mm", 5000000.0),
#     ],
# )
def test_conversions_calculation_combined(
    unit_registry, from_unit, from_value, to_unit, expected_value
):
    from_quantity = Quantity(value=from_value, unit=from_unit)
    to_quantity = unit_registry.convert(from_quantity, to_unit)

    assert to_quantity.value == pytest.approx(expected_value)


def test_conversion_unknown_units_fails(unit_registry, convert_value):
    from_value = 1
    from_unit = "unknown_unit"
    to_unit = "mm"

    with pytest.raises(KeyError):
        convert_value(from_value, from_unit, to_unit)


def test_conversion_no_conv_path_fails(unit_registry, convert_value):
    from_value = 1
    from_unit = "mi"
    to_unit = "mm"

    with pytest.raises(ValueError):
        convert_value(from_value, from_unit, to_unit)

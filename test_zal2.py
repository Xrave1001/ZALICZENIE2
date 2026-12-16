import pytest
from zal2 import Reagent, DangerousReagent, Container, NegativeVolume
from zal2 import EmptyString, ReagentNotFound, ObjectAlreadyInContainer
from zal2 import NonPositiveCapacity


def test_create_Reagent():
    my_reagent = Reagent("Water", "H20", 200)
    assert my_reagent.name() == "Water"
    assert my_reagent.formula() == 'H20'
    assert my_reagent.volume() == 200


def test_create_Reagent_invalid_data():
    with pytest.raises(EmptyString):
        Reagent("", "H20", 200)
    with pytest.raises(EmptyString):
        Reagent("Water", "", 200)
    with pytest.raises(NegativeVolume):
        Reagent("Water", "H20", -100)
    with pytest.raises(NegativeVolume):
        Reagent("Water", "H20", 0)


def test_reagent_str():
    my_reagent = Reagent("Water", "H20", 200)
    assert str(my_reagent) == f'Reagent: {"Water"}. Formula: {"H20"}. Volume: {200} ml. '


def test_create_Dangerous_Reagent():
    my_reagent = DangerousReagent("Water", "H20", 200, "Toxic")
    assert my_reagent.warning() == "Toxic"


def test_create_Dangerous_Reagent_invalid_data():
    with pytest.raises(EmptyString):
        DangerousReagent("Water", "H20", 200, "")


def test_create_Container():
    my_container = Container(3)
    assert my_container.capacity() == 3
    assert my_container.storage() == []


def test_create_Container_invalid_data():
    with pytest.raises(NonPositiveCapacity):
        Container(-3)
    with pytest.raises(NonPositiveCapacity):
        Container(0)


def test_add_to_container():
    my_reagent = Reagent("Water", "H20", 200)
    my_container = Container(3)
    my_container.add_reagent(my_reagent)
    assert my_container.storage() == [my_reagent]


def test_cannot_add_same_objects():
    my_reagent = Reagent("Water", "H20", 200)
    my_container = Container(3)
    my_container.add_reagent(my_reagent)
    with pytest.raises(ObjectAlreadyInContainer):
        my_container.add_reagent(my_reagent)
    assert my_container.storage() == [my_reagent]


def test_add_beyond_capacity():
    water = Reagent("Water", "H20", 200)
    salt_water = DangerousReagent("Water", "H20", 300, "Toxic")
    my_container = Container(1)
    my_container.add_reagent(water)
    with pytest.raises(ValueError):
        my_container.add_reagent(salt_water)
    assert my_container.storage() == [water]


def test_add_to_max_capacity():
    water = Reagent("Water", "H20", 200)
    salt_water = DangerousReagent("Water", "H20", 300, "Toxic")
    my_container = Container(2)
    my_container.add_reagent(water)
    my_container.add_reagent(salt_water)
    assert my_container.storage() == [water, salt_water]


def test_delete_reagent():
    my_reagent = Reagent("Water", "H20", 200)
    my_container = Container(3)
    my_container.add_reagent(my_reagent)
    my_container.delete_reagent(my_reagent)
    assert my_container.storage() == []


def test_delete_reagent_not_in_storage():
    my_reagent = Reagent("Water", "H20", 200)
    my_container = Container(3)
    with pytest.raises(ReagentNotFound):
        my_container.delete_reagent(my_reagent)
    assert my_container.storage() == []


def test_check_if_in():
    my_reagent = Reagent("Water", "H20", 200)
    salt_water = DangerousReagent("Water", "H20", 300, "Toxic")
    my_container = Container(3)
    my_container.add_reagent(my_reagent)
    assert my_container.check_if_in(my_reagent) is True
    assert my_container.check_if_in(salt_water) is False


def test_total_volume():
    water = Reagent("Water", "H20", 200)
    salt_water = DangerousReagent("Water", "H20", 300, "Toxic")
    my_container = Container(4)
    my_container.add_reagent(water)
    my_container.add_reagent(salt_water)
    assert my_container.total_volume() == 500


def test_total_volume_zero():
    my_container = Container(2)
    assert my_container.total_volume() == 0


def test_space_left():
    water = Reagent("Water", "H20", 200)
    salt_water = DangerousReagent("Water", "H20", 300, "Toxic")
    my_container = Container(5)
    my_container.add_reagent(water)
    my_container.add_reagent(salt_water)
    assert my_container.space_left() == 3


def test_space_left_zero():
    water = Reagent("Water", "H20", 200)
    salt_water = DangerousReagent("Water", "H20", 300, "Toxic")
    my_container = Container(2)
    my_container.add_reagent(water)
    my_container.add_reagent(salt_water)
    assert my_container.space_left() == 0


def test_space_left_max():
    my_container = Container(2)
    assert my_container.space_left() == 2


def test_str_container():
    water = Reagent("Water", "H20", 200)
    salt_water = DangerousReagent("Water", "H20", 300, "Toxic")
    my_container = Container(2)
    my_container.add_reagent(water)
    my_container.add_reagent(salt_water)
    assert str(my_container) == (
        f"Capacity: 2\n"
        f"Reagents:\n"
        f"{str(water)}\n"
        f"{str(salt_water)}\n"
        f"Total Volume: {500}\n"
        f'Space left: {0}'
    )


def test_str_empty_container():
    my_container = Container(2)
    assert str(my_container) == (
        f"Capacity: 2\n"
        f"Total Volume: {0}\n"
        f'Space left: {2}'
    )

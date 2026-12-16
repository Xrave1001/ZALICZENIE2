class NegativeVolume(Exception):
    pass


class EmptyString(Exception):
    pass


class ReagentNotFound(Exception):
    pass


class ObjectAlreadyInContainer(Exception):
    pass


class NonPositiveCapacity(Exception):
    pass


class Reagent:
    def __init__(self, name: str, formula: str, volume: int) -> None:
        if not name:
            raise EmptyString
        if not formula:
            raise EmptyString
        if volume <= 0:
            raise NegativeVolume
        self._name = name
        self._formula = formula
        self._volume = volume

    def name(self) -> str:
        return self._name

    def formula(self) -> str:
        return self._formula

    def volume(self) -> int:
        return self._volume

    def __str__(self) -> str:
        return (
            f'Reagent: {self._name}. '
            f'Formula: {self._formula}. '
            f'Volume: {self._volume} ml. '
        )


class DangerousReagent(Reagent):
    def __init__(self, name: int, formula: str, volume: int, warning: str) -> None:
        super().__init__(name, formula, volume)
        if not warning:
            raise EmptyString
        self._warning = warning

    def warning(self) -> str:
        return self._warning

    def __str__(self) -> str:
        return (
            f'Reagent: {self._name}. '
            f'Formula: {self._formula}. '
            f'Volume: {self._volume} ml. '
            f'Warning: {self._warning} '
        )


class Container:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise NonPositiveCapacity
        self._capacity = capacity
        self._storage = []

    def capacity(self) -> int:
        return self._capacity

    def storage(self) -> list:
        return self._storage

    def add_reagent(self, reagent: Reagent) -> None:
        if not reagent:
            raise ValueError
        for item in self._storage:
            if item == reagent:
                raise ObjectAlreadyInContainer
        if len(self._storage)+1 > self._capacity:
            raise ValueError
        self._storage.append(reagent)

    def delete_reagent(self, reagent: Reagent) -> None:
        new_storage = []
        if reagent not in self._storage:
            raise ReagentNotFound
        for item in self._storage:
            if item != reagent:
                new_storage.append(item)
        self._storage = new_storage

    def check_if_in(self, reagent: Reagent) -> bool:
        for item in self._storage:
            if item == reagent:
                return True
        return False

    def total_volume(self) -> int:
        total_volume = 0
        for item in self._storage:
            total_volume += item.volume()
        return total_volume

    def space_left(self) -> int:
        space_left = self._capacity - len(self._storage)
        return space_left

    def __str__(self) -> str:
        mess = f"Capacity: {self._capacity}\n"
        if len(self._storage) > 0:
            mess += 'Reagents:\n'
            for item in self._storage:
                mess += str(item)
                mess += '\n'
        mess += f"Total Volume: {self.total_volume()}\n"
        mess += f'Space left: {self.space_left()}'

        return mess

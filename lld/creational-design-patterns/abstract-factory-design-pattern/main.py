from abc import ABC, abstractmethod
from typing import Callable

class Component(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

class IButton(Component):
    pass

class ICheckBox(Component):
    pass


class LightButton(IButton):
    def render(self) -> str:
        return "Light Button 🔳"

class DarkButton(IButton):
    def render(self):
        return "Dark Button 🔲"

class LightCheckBox(ICheckBox):
    def render(self) -> str:
        return "Light checkbox ✅"

class DarkCheckBox(ICheckBox):
    def render(self) -> str:
        return "Dark checkbox ☑"

class UIFactory(ABC):
    @abstractmethod
    def create_button(self) -> IButton:
        pass

    @abstractmethod
    def create_checkbox(self) -> ICheckBox:
        pass

class LightUI(UIFactory):
    def create_button(self) -> IButton:
        return LightButton()

    def create_checkbox(self) -> ICheckBox:
        return LightCheckBox()

class DarkUI(UIFactory):
    def create_button(self) -> IButton:
        return DarkButton()

    def create_checkbox(self) -> ICheckBox:
        return DarkCheckBox()


class UIService:
    _theme_list: dict[str, str]= {"light" : "light", "dark" : "dark"}
    _ui_list: dict[str , type[UIFactory]] = {"light" : LightUI, "dark" : DarkUI}
    _component_list: dict[str , Callable[[UIFactory],Component]] = {"button" : lambda factory : factory.create_button(), "checkbox" : lambda factory : factory.create_checkbox()}

    def __init__(self, theme: str) -> None:
        if theme in self._theme_list:
            self._theme = self._theme_list[theme]
            self._ui: UIFactory = self._ui_list[self._theme]()
        else:
            raise NotImplementedError
    
    @property
    def theme(self) -> str:
        return self._theme

    @theme.setter
    def theme(self, theme: str) -> None:
        if theme in self._theme_list:
            self._theme = self._theme_list[theme]
            self._ui = self._ui_list[self._theme]()
        else:
            raise NotImplementedError

    def get_component(self, cmp: str) -> Component:
        if cmp not in self._component_list:
            raise ValueError(f"Unsupported component: {cmp!r}")
        
        creator = self._component_list[cmp]
        component = creator(self._ui)
        
        if component is None:
            raise RuntimeError(f"Factory {type(self._ui).__name__} returned None for {cmp!r}")
        return component
    



def main() -> None:
    ui_service: UIService = UIService(theme="light")
    button = ui_service.get_component("button")
    print(button.render())

    ui_service.theme = "dark"
    button = ui_service.get_component("button")
    print(button.render())

if __name__ == "__main__":
    main()
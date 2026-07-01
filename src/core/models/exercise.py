

class Exercise:
    
    def __init__(self,id: int, name: str, is_active: bool = True):
        self.id = id
        self.name = name
        self.is_active = is_active

    def rename(self,name) -> None:
        self.name = name

    def get_id(self) -> int:
        return self.id
    
    def get_name(self) -> str:
        return self.name

    
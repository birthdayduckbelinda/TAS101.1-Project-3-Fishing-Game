from submarine import Submarine
from entity import Entity

class Scene:
    submarine: Submarine
    diabetes_level = int
    diabetes_progress = float
    entity_list: list[Entity] = []

    def tick():
        pass
    def spawn(self, entity:Entity):
        self.entity_list.append(entity)
    def render(self, screen: pygame.Surface):
        for entity in self.entity_list:
            entity.render(screen)

    
        


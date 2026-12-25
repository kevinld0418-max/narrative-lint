import networkx as nx
from .schemas import CharacterSnapshot, LifeStatus, NarrativeEvent


class TemporalStateGraph:
    def __init__(self) -> None:
        self.graph = nx.DiGraph()
        self.latest_state: dict[str, CharacterSnapshot] = {}
        self._last_node_id: dict[str, str] = {}

    def apply_event(self, event: NarrativeEvent) -> CharacterSnapshot:
        prev = self.latest_state.get(event.actor)
        status = prev.status if prev else LifeStatus.ALIVE
        location = prev.location if prev else None
        attributes = dict(prev.attributes) if prev else {}

        if event.action_type == "DIE":
            status = LifeStatus.DECEASED
        elif event.action_type == "MOVE" and event.target_location:
            location = event.target_location

        snap = CharacterSnapshot(
            name=event.actor,
            chapter=event.chapter,
            status=status,
            location=location,
            attributes=attributes,
        )
        node_id = f"{event.actor}:ch{event.chapter}:L{event.line_number}"
        self.graph.add_node(node_id, snapshot=snap, event=event)

        if prev is not None and event.actor in self._last_node_id:
            self.graph.add_edge(
                self._last_node_id[event.actor],
                node_id,
                action=event.action_type,
                chapter_delta=event.chapter - prev.chapter,
            )

        self._last_node_id[event.actor] = node_id
        self.latest_state[event.actor] = snap
        return snap

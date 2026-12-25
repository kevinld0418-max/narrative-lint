import re
from .schemas import NarrativeEvent


_PARTICLES = ("은", "는", "이", "가", "을", "를", "과", "와", "도", "만", "의", "에서", "에게", "한테")

_DEATH_PATTERNS = (
    re.compile(r"(?P<actor>[가-힣A-Za-z0-9_]+)(?:은|는|이|가|을|를)?\s*(?:사망했다|죽었다|숨졌다|전사했다)"),
)
_MOVE_PATTERNS = (
    re.compile(r"(?P<actor>[가-힣A-Za-z0-9_]+)(?:은|는|이|가)?\s*(?P<loc>[가-힣A-Za-z0-9_]+)(?:으로|로|에|에서)\s*(?:이동했다|향했다|도착했다|떠났다)"),
)
_SPEAK_PATTERN = re.compile(r'(?P<actor>[가-힣A-Za-z0-9_]+)(?:은|는|이|가)?\s*(?:말했다|외쳤다|중얼거렸다|대답했다)')


def strip_particle(token: str) -> str:
    for p in sorted(_PARTICLES, key=len, reverse=True):
        if token.endswith(p) and len(token) > len(p):
            return token[: -len(p)]
    return token


def parse_chapter(chapter: int, text: str) -> list[NarrativeEvent]:
    events: list[NarrativeEvent] = []
    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue

        matched = False
        for pat in _DEATH_PATTERNS:
            m = pat.search(line)
            if m:
                actor = strip_particle(m.group("actor"))
                events.append(
                    NarrativeEvent(
                        chapter=chapter,
                        line_number=line_no,
                        actor=actor,
                        action_type="DIE",
                        raw_excerpt=line,
                    )
                )
                matched = True
                break
        if matched:
            continue

        for pat in _MOVE_PATTERNS:
            m = pat.search(line)
            if m:
                actor = strip_particle(m.group("actor"))
                loc = strip_particle(m.group("loc"))
                events.append(
                    NarrativeEvent(
                        chapter=chapter,
                        line_number=line_no,
                        actor=actor,
                        action_type="MOVE",
                        target_location=loc,
                        raw_excerpt=line,
                    )
                )
                matched = True
                break
        if matched:
            continue

        m_speak = _SPEAK_PATTERN.search(line)
        if m_speak:
            actor = strip_particle(m_speak.group("actor"))
            events.append(
                NarrativeEvent(
                    chapter=chapter,
                    line_number=line_no,
                    actor=actor,
                    action_type="SPEAK",
                    raw_excerpt=line,
                )
            )
    return events

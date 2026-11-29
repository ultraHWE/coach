import pytest

from coachkit.app.lifetime import Lifetime


class FakeClock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


def make(clock: FakeClock) -> Lifetime:
    return Lifetime(idle_timeout=10, goodbye_grace=3, startup_grace=60, clock=clock)


def test_startup_grace_gives_the_browser_time_to_open(clock):
    life = make(clock)
    clock.advance(59)
    assert not life.expired()
    clock.advance(2)
    assert life.expired()


def test_heartbeats_keep_it_alive(clock):
    life = make(clock)
    for _ in range(20):
        clock.advance(5)
        life.heartbeat()
        assert not life.expired()
    clock.advance(11)
    assert life.expired()


def test_goodbye_stops_it_soon_unless_a_new_page_appears(clock):
    life = make(clock)
    life.heartbeat()
    life.goodbye()
    assert 0 < life.seconds_left() <= 3
    clock.advance(1)
    life.heartbeat()  # a reload: the new page checks in
    assert life.seconds_left() == 10
    life.goodbye()
    clock.advance(3.5)
    assert life.expired()


def test_goodbye_never_extends_the_deadline(clock):
    life = make(clock)
    life.heartbeat()
    clock.advance(9)
    life.goodbye()
    assert life.seconds_left() == pytest.approx(1)


def test_quit_is_immediate_and_final(clock):
    life = make(clock)
    life.quit()
    assert life.expired() and life.quit_requested
    life.heartbeat()
    assert life.expired()


def test_timeouts_must_be_sensible():
    with pytest.raises(ValueError):
        Lifetime(idle_timeout=0)

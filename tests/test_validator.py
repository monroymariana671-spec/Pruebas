from datetime import date, time, timedelta

import pytest

from app.exceptions import (
    InvalidCustomerError,
    InvalidServiceError,
    InvalidDurationError,
    InvalidReservationDateError,
    InvalidReservationTimeError,
)
from app.validators import (
    validate_customer_name,
    validate_service,
    validate_duration,
    validate_reservation_date,
    validate_reservation_time,
)


def test_validate_customer_name_strips_whitespace():
    nombre = "Juan Perez "
    result = validate_customer_name(nombre)
    assert result == "Juan Perez"


def test_validate_customer_name_rejects_short_name():
    with pytest.raises(InvalidCustomerError):
        validate_customer_name("Jo")


def test_validate_service_converts_to_uppercase():
    result = validate_service("soporte")
    assert result == "SOPORTE"


def test_validate_service_accepts_valid_service():
    result = validate_service("DESARROLLO")
    assert result == "DESARROLLO"


def test_validate_service_rejects_disallowed_service():
    with pytest.raises(InvalidServiceError):
        validate_service("MARKETING")


def test_validate_duration_accepts_thirty_minutes():
    result = validate_duration(30)
    assert result == 30


def test_validate_duration_accepts_sixty_minutes():
    result = validate_duration(60)
    assert result == 60


def test_validate_duration_rejects_disallowed_duration():
    with pytest.raises(InvalidDurationError):
        validate_duration(45)


def test_validate_reservation_date_rejects_past_date():
    past_date = date.today() - timedelta(days=1)
    with pytest.raises(InvalidReservationDateError):
        validate_reservation_date(past_date)


def test_validate_reservation_date_rejects_weekend():
    today = date.today()
    days_for_saturday = (5 - today.weekday()) % 7
    saturday = today + timedelta(days=days_for_saturday)
    with pytest.raises(InvalidReservationDateError):
        validate_reservation_date(saturday)


def test_validate_reservation_date_accepts_future_business_day():
    tomorrow = date.today() + timedelta(days=1) 
    days_for_monday = (0 - tomorrow.weekday()) % 7 
    monday = tomorrow + timedelta(days=days_for_monday) 
    result = validate_reservation_date(monday) 
    assert result == monday


def test_validate_reservation_time_accepts_time_within_business_hours():
    result = validate_reservation_time(time(10, 0))
    assert result == time(10, 0)


def test_validate_reservation_time_rejects_time_before_opening():
    with pytest.raises(InvalidReservationTimeError):
        validate_reservation_time(time(8, 0))


def test_validate_reservation_time_rejects_time_after_closing():
    with pytest.raises(InvalidReservationTimeError):
        validate_reservation_time(time(18, 0))

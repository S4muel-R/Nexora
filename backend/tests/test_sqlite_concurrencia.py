"""INC-013: dos peticiones simultáneas no deben fallar con «database is locked» en SQLite.

Reproduce de forma determinista lo que ocurrió en CP-S26: una transacción lee y luego escribe
(como el traslado de HU09-E2) mientras otro hilo escribe y confirma (como el guardado de la
sesión en cada petición). Con transacciones diferidas SQLite detecta el bloqueo mutuo y
rechaza la escritura de inmediato; con la configuración del proyecto ambas terminan.
"""

import threading
import time

import pytest
from django.db.backends.sqlite3.base import DatabaseWrapper

from config import settings as project_settings


def _connection(path, options):
    wrapper = DatabaseWrapper(
        {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": str(path),
            "OPTIONS": dict(options),
            "ATOMIC_REQUESTS": False,
            "AUTOCOMMIT": True,
            "CONN_MAX_AGE": 0,
            "CONN_HEALTH_CHECKS": False,
            "TIME_ZONE": None,
            "USER": "",
            "PASSWORD": "",
            "HOST": "",
            "PORT": "",
            "TEST": {},
        },
        alias="inc013",
    )
    return wrapper


def _race(path, options):
    setup = _connection(path, options)
    with setup.cursor() as cursor:
        cursor.execute("CREATE TABLE inscripcion (id INTEGER PRIMARY KEY, grupo INTEGER)")
        cursor.execute("CREATE TABLE sesion (id INTEGER PRIMARY KEY, vence INTEGER)")
        cursor.execute("INSERT INTO inscripcion VALUES (1, 1)")
        cursor.execute("INSERT INTO sesion VALUES (1, 0)")
    setup.close()

    errors = []
    reading = threading.Event()

    def traslado():
        conn = _connection(path, options)
        try:
            with _atomic(conn):
                with conn.cursor() as cursor:
                    cursor.execute("SELECT grupo FROM inscripcion WHERE id = 1")
                    cursor.fetchone()
                    reading.set()
                    time.sleep(0.3)
                    cursor.execute("UPDATE inscripcion SET grupo = 2 WHERE id = 1")
        except Exception as exc:  # noqa: BLE001
            errors.append(("traslado", exc))
        finally:
            conn.close()

    def guardar_sesion():
        conn = _connection(path, options)
        reading.wait(2)
        try:
            with _atomic(conn):
                with conn.cursor() as cursor:
                    cursor.execute("UPDATE sesion SET vence = vence + 1 WHERE id = 1")
        except Exception as exc:  # noqa: BLE001
            errors.append(("sesion", exc))
        finally:
            conn.close()

    threads = [threading.Thread(target=traslado), threading.Thread(target=guardar_sesion)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(30)
    return errors


class _atomic:
    """Abre la transacción como lo hace transaction.atomic en SQLite: BEGIN explícito
    (según transaction_mode) antes de la primera lectura."""

    def __init__(self, conn):
        self.conn = conn

    def __enter__(self):
        self.conn.ensure_connection()
        self.conn._start_transaction_under_autocommit()
        return self.conn

    def __exit__(self, exc_type, exc, tb):
        self.conn.connection.execute("COMMIT" if exc_type is None else "ROLLBACK")
        return False


DEFERRED = {"transaction_mode": "DEFERRED", "timeout": 5}


def test_inc_013_con_transacciones_diferidas_sqlite_rechaza_la_escritura(
    tmp_path, django_db_blocker
):
    """Control: sin la corrección el escenario falla, así que la prueba discrimina."""
    with django_db_blocker.unblock():
        errors = _race(tmp_path / "diferida.sqlite3", DEFERRED)
    assert errors, "se esperaba «database is locked» con transacciones diferidas"
    assert "locked" in str(errors[0][1])


def test_inc_013_la_configuracion_del_proyecto_evita_el_bloqueo(tmp_path, django_db_blocker):
    with django_db_blocker.unblock():
        errors = _race(tmp_path / "proyecto.sqlite3", project_settings.SQLITE_OPTIONS)
    assert errors == []


@pytest.mark.skipif(
    project_settings.DATABASES["default"]["ENGINE"] != "django.db.backends.sqlite3",
    reason="solo aplica cuando la base es SQLite (local y pruebas de sistema)",
)
def test_inc_013_sqlite_usa_transacciones_inmediatas():
    options = project_settings.DATABASES["default"]["OPTIONS"]
    assert options["transaction_mode"] == "IMMEDIATE"

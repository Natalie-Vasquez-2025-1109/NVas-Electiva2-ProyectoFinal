from app import app, build_greeting


def test_build_greeting_por_defecto():
    assert build_greeting() == "¡Hola Mundo!"


def test_build_greeting_con_nombre():
    assert build_greeting("ITLA") == "¡Hola ITLA!"


def test_pagina_principal_muestra_hola_mundo():
    respuesta = app.test_client().get("/")
    assert respuesta.status_code == 200
    assert "text/html" in respuesta.content_type
    assert "¡Hola Mundo!" in respuesta.get_data(as_text=True)


def test_health_responde_ok():
    respuesta = app.test_client().get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["status"] == "ok"


def test_ruta_inexistente_devuelve_404():
    respuesta = app.test_client().get("/no-existe")
    assert respuesta.status_code == 404

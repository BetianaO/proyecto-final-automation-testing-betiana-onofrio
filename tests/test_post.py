import pytest

from pages.post_api_page import PostSApi
from utils.logger import logger
import pytest_check as check


api = PostSApi() 

def test_get_one_post():
    logger.info("Obteniendo un post")

    response = api.get_one_post(1)  

    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )
    
    body = response.json()

    check.equal(
        body["id"],
        1,
        "EL ID NO COINCIDE"
    )

def test_post():
    logger.info("Obteniendo los posts")

    response = api.get_post()

    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    post = response.json()

    check.is_true(
        len(post) > 0,
        "No se obtuvieron posts"
    )

    check.is_true(
        isinstance(post, list),
        "La respuesta no es una lista"
    )
    
def test_create_post(post_data):

    logger.info("CREANDO POSTS")

    response = api.create_post(
        post_data["title"],
        post_data["body"],
        post_data["userId"]
    )

    check.equal(
        response.status_code,
        201,
        "NO SE CREO EL POST"
    )
Proyecto Final - Automatización de Pruebas con Selenium y Pytest
Propósito del proyecto

Este proyecto tiene como objetivo automatizar pruebas funcionales sobre la aplicación web SauceDemo y pruebas de API utilizando JSONPlaceholder, aplicando buenas prácticas de automatización y organización del código mediante el patrón Page Object Model (POM).

A diferencia de un trabajo anterior, en este proyecto se implementó el patrón POM, permitiendo separar la lógica de interacción con las páginas de los casos de prueba, logrando un código más organizado, reutilizable y fácil de mantener.

Tecnologías utilizadas
Python 3.13
Selenium WebDriver
Pytest
pytest-html
pytest-check
Faker
Requests
ChromeDriver
Visual Studio Code

Aplicaciones y servicios utilizados
SauceDemo para las pruebas de automatización web.
JSONPlaceholder para la automatización de pruebas de API: https://jsonplaceholder.typicode.com/

Estructura del proyecto
ProyectoFinal/
│
├── pages/              # Clases Page Object
├── tests/              # Casos de prueba
├── utils/              # Datos y utilidades
├── reports/            # Reportes HTML
├── screenshots/        # Capturas de pantalla
├── conftest.py         # Fixtures y configuración de Pytest
├── pytest.ini          # Configuración de Pytest
├── requirements.txt    # Dependencias del proyecto
└── README.md

Autor

Betty Onofrio
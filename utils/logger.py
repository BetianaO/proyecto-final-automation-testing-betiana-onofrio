import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/execution.log", #como se va a llamar, donde esta ubicado. Aca va a guardar todas las ejecuciones
    level= logging.INFO,
    format= '%(asctime)s %(levelname)s %(name)s – %(message)s', #formato que van a aparecer los reportes
    force=True  #fuerze la ejecución
)

logger = logging.getLogger(__name__)
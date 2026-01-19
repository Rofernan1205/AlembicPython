
import alembic.config
import alembic.command
import os

def update_database():
    base_path = os.path.dirname(os.path.abspath(__file__))
    ini_path = os.path.join(base_path, "alembic.ini")

    cfg = alembic.config.Config(ini_path)
    print(cfg)
    alembic.command.upgrade(cfg,'head')
    print("Base de datos actualizado")

    # Deber ejecuatar en comando alembic revision --autogenerate -m "version_inicial" en bash
    # Antes de ejecutar la funcion update_database()


if __name__ == '__main__':
    update_database()



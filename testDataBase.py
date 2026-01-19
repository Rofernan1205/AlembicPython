from src.database.connection import SessionLocal
from src.models import Productos, Categorias


def crear_categoria(db, **datos_cat):
    nueva_cat = Categorias(**datos_cat)  # Desempaqueta por ejemplo: nombre="Bebidas"
    db.add(nueva_cat)
    db.flush()
    return nueva_cat


def crear_producto(db, obj_categoria, **datos_prod):
    nuevo_prod = Productos(
        categoria=obj_categoria,
        **datos_prod
    )
    db.add(nuevo_prod)
    return nuevo_prod


def ejecutar_prueba():
    db = SessionLocal()
    try:
        cat = crear_categoria(db, nombre="Snacks")

        prod = crear_producto(
            db,
            cat,
            nombre="Papas Lay's",
        )

        db.commit()
        print(f"✅ Registrado: {prod.nombre} en la categoría {cat.nombre}")

    except Exception as e:
        db.rollback()
        print(f"❌ Error: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    ejecutar_prueba()
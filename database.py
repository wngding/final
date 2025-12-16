from app import app
from models import db, User, Product, Supplier, Warehouse

def init_db():
    with app.app_context():
        # Повністю пересоздаємо всі таблиці (ОБЕРЕЖНО: видалить старі дані)
        db.drop_all()
        db.create_all()

        # Адмін
        if User.query.filter_by(username='admin').first() is None:
            admin = User(
                username='admin1',
                email='admin1@email.com',
                role='admin'
            )
            admin.password = 'admin1'   # тут хешується
        
        if User.query.filter_by(username='manager').first() is None:
            manager = User(
                username='manager1',
                email='manager1@email.com',
                role='manager'
            )
            manager.password = 'manager1'

        if User.query.filter_by(username='user').first() is None:
            user = User(
                username='user1',
                email='user1@gmail.com',
                role='user'
            )
            user.password = 'user1'            
        db.session.commit()

        # Постачальники
        if Supplier.query.count() == 0:
            s1 = Supplier(
                name="ТОВ 'СвітлоПостач'",
                contact_person="Іван Іванов",
                phone="+380671112233",
                email="info@svitlo.com",
                address="Київ, вул. Світла, 1"
            )
            s2 = Supplier(
                name="ФОП Петренко",
                contact_person="Петренко Петро",
                phone="+380501234567",
                email="petrenko@example.com",
                address="Львів, вул. Зелена, 12"
            )
            db.session.add_all([s1, s2])

        # Склади
        if Warehouse.query.count() == 0:
            w1 = Warehouse(
                name="Головний склад",
                address="Київ, вул. Складська, 3",
                manager="Коваленко О.О.",
                capacity=1000
            )
            w2 = Warehouse(
                name="Регіональний склад",
                address="Львів, вул. Промислова, 7",
                manager="Іванчук І.П.",
                capacity=500
            )
            db.session.add_all([w1, w2])

        db.session.flush()  # щоб у supplier/warehouse зʼявились id

        # Товари
        if Product.query.filter_by(sku='SKU001').first() is None:
            prod1 = Product(
                name="Ліхтарик",
                sku="SKU001",
                price=200,
                quantity=100,
                description="LED-ліхтарик потужний",
                supplier_id=1,
                warehouse_id=1
            )
            prod2 = Product(
                name="Лампа",
                sku="SKU002",
                price=100,
                quantity=150,
                description="Світлодіодна лампа",
                supplier_id=2,
                warehouse_id=2
            )
            db.session.add_all([prod1, prod2])

        db.session.commit()
        print("Базу даних пересоздано та наповнено тестовими даними.")

if __name__ == "__main__":
    init_db()
import os
import django

# Устанавливаем настройки Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop_project.settings')
django.setup()

from django.contrib.auth.models import User
from shop.models import Category, Product

def seed():
    print("=== Начало сидирования базы данных ===")

    # 1. Создание суперпользователя
    admin_username = 'admin'
    admin_password = 'adminpass123'
    admin_email = 'admin@example.com'

    if not User.objects.filter(username=admin_username).exists():
        print(f"Создание суперпользователя '{admin_username}'...")
        User.objects.create_superuser(
            username=admin_username,
            email=admin_email,
            password=admin_password,
            first_name='Администратор',
            last_name='Магазина'
        )
        print("Суперпользователь успешно создан!")
    else:
        print(f"Суперпользователь '{admin_username}' уже существует.")

    # 2. Удаление старых данных (опционально для чистого сидирования)
    print("Очистка старых категорий и товаров...")
    Product.objects.all().delete()
    Category.objects.all().delete()

    # 3. Создание категорий
    print("Создание категорий...")
    cat_clothing = Category.objects.create(name="Одежда", slug="clothing")
    cat_footwear = Category.objects.create(name="Обувь", slug="footwear")
    cat_outerwear = Category.objects.create(name="Верхняя одежда", slug="outerwear")

    # 4. Создание товаров
    # Путь к изображениям относительно MEDIA_ROOT (который настроен как BASE_DIR / 'media')
    # Изображения уже скопированы в media/products/
    products_data = [
        {
            "category": cat_clothing,
            "name": "Спортивный костюм",
            "slug": "sport-suit",
            "price": 50000,
            "image": "products/magaz1.jpg",
            "description": "Премиальный спортивный костюм из плотного и мягкого хлопкового трикотажа. Отлично сидит по фигуре, обеспечивает вентиляцию и сохраняет тепло. Идеален для спорта и повседневной носки."
        },
        {
            "category": cat_clothing,
            "name": "Штаны",
            "slug": "pants",
            "price": 12000,
            "image": "products/magaz6.jpg",
            "description": "Классические спортивные штаны с эластичным поясом на шнурке. Мягкий флисовый начес внутри гарантирует комфорт в прохладную погоду. Карманы на молнии для ценных вещей."
        },
        {
            "category": cat_footwear,
            "name": "Кроссовки",
            "slug": "sneakers",
            "price": 20000,
            "image": "products/magaz4.jpg",
            "description": "Легкие и дышащие городские кроссовки с амортизирующей подошвой. Отличное сцепление с поверхностью, современный технологичный дизайн. Подходят для активного отдыха."
        },
        {
            "category": cat_outerwear,
            "name": "Аляска",
            "slug": "alaska-jacket",
            "price": 70000,
            "image": "products/magaz5.jpg",
            "description": "Теплая зимняя куртка-парка 'Аляска' с глубоким капюшоном и опушкой из искусственного меха. Водонепроницаемая мембранная ткань, современный экологичный утеплитель выдерживает морозы до -30°C."
        },
        {
            "category": cat_outerwear,
            "name": "Кожаная куртка",
            "slug": "leather-jacket",
            "price": 85000,
            "image": "products/magaz2.jpg",
            "description": "Стильная куртка-косуха из высококачественной натуральной кожи. Надежная металлическая фурнитура YKK, регулируемый поясной ремень. Бессмертная классика для брутального образа."
        },
        {
            "category": cat_clothing,
            "name": "Свитшот",
            "slug": "sweatshirt",
            "price": 18000,
            "image": "products/magaz3.jpg",
            "description": "Минималистичный оверсайз свитшот из футера трехнитки без начеса. Круглый вырез, спущенное плечо, эластичные манжеты. Базовая вещь в любом гардеробе."
        },
        {
            "category": cat_footwear,
            "name": "Зимние ботинки",
            "slug": "winter-boots",
            "price": 35000,
            "image": "products/magaz7.jpg",
            "description": "Прочные зимние ботинки из натурального нубука на толстой рельефной подошве. Натуральный мех внутри обеспечивает максимальную защиту от холода и влаги. Нержавеющая фурнитура."
        },
        {
            "category": cat_clothing,
            "name": "Худи",
            "slug": "hoodie",
            "price": 16000,
            "image": "products/magaz8.jpg",
            "description": "Удобное оверсайз худи с объемным капюшоном и накладным карманом-кенгуру. Сделано из плотного хлопка с начесом, согреет вас в любые холода и создаст уютный образ."
        }
    ]

    print("Создание товаров...")
    for prod in products_data:
        Product.objects.create(
            category=prod["category"],
            name=prod["name"],
            slug=prod["slug"],
            price=prod["price"],
            image=prod["image"],
            description=prod["description"],
            available=True
        )
        print(f"Товар '{prod['name']}' добавлен.")

    print("=== Сидирование завершено успешно! ===")

if __name__ == '__main__':
    seed()

import datetime
from django.utils import timezone
from accounts.models import User
from poultry.models import Farm, Batch, DailyRecord, EggProduction, Expense, Sale

admin = User.objects.get(username='admin')

# 1. Create Farms
f1, _ = Farm.objects.get_or_create(
    owner=admin,
    name='Green Valley Broiler Farm',
    defaults={
        'location': 'Savar, Dhaka',
        'farm_type': 'BROILER',
        'capacity': 5000,
        'start_date': datetime.date(2026, 8, 1),
    }
)

f2, _ = Farm.objects.get_or_create(
    owner=admin,
    name='Golden Egg Layer Farm',
    defaults={
        'location': 'Gazipur Sadar',
        'farm_type': 'LAYER',
        'capacity': 3000,
        'start_date': datetime.date(2026, 7, 15),
    }
)

# 2. Create Batches
b1, _ = Batch.objects.get_or_create(
    farm=f1,
    code='BATCH-BR-01',
    defaults={
        'poultry_type': 'BROILER',
        'start_date': datetime.date(2026, 10, 1),
        'initial_bird_count': 2500,
        'purchase_price_per_bird': 1.60,
        'is_active': True,
        'notes': 'High quality Cobb 500 chicks',
    }
)

b2, _ = Batch.objects.get_or_create(
    farm=f2,
    code='BATCH-LY-01',
    defaults={
        'poultry_type': 'LAYER',
        'start_date': datetime.date(2026, 9, 1),
        'initial_bird_count': 2000,
        'purchase_price_per_bird': 2.40,
        'is_active': True,
        'notes': 'Novogen White pullets in peak production',
    }
)

# 3. Create_Daily_Records
today = datetime.date.today()
for i in range(7):
    d = today - datetime.timedelta(days=i)
    DailyRecord.objects.get_or_create(
        batch=b1,
        record_date=d,
        defaults={
            'feed_amount_kg': 320.5 + i,
            'water_liters': 650.0 + (i * 2),
            'dead_count': 2 if i % 2 == 0 else 1,
            'sick_count': 1 if i % 3 == 0 else 0,
            'medicine_used': i == 2,
            'medicine_quantity': 5.0 if i == 2 else 0.0,
            'notes': 'Routine health check completed'
        }
    )
    DailyRecord.objects.get_or_create(
        batch=b2,
        record_date=d,
        defaults={
            'feed_amount_kg': 230.0 + (i * 0.5),
            'water_liters': 480.0,
            'dead_count': 1 if i == 4 else 0,
            'sick_count': 0,
            'medicine_used': False,
            'medicine_quantity': 0,
            'notes': 'Normal feeding routine'
        }
    )

# 4. Create Egg Productions
for i in range(7):
    d = today - datetime.timedelta(days=i)
    EggProduction.objects.get_or_create(
        batch=b2,
        production_date=d,
        defaults={
            'egg_count': 1820 + (i * 10),
            'damaged_egg_count': 12,
            'notes': 'Morning and afternoon collection'
        }
    )

# 5. Create Expenses
expenses_data = [
    (f1, b1, 'BATCH', 'Feed', 1250.00, today - datetime.timedelta(days=5), 'Broiler Starter and Grower feed bags'),
    (f1, b1, 'BATCH', 'Medicine', 140.00, today - datetime.timedelta(days=4), 'Vaccines and electrolytes'),
    (f2, b2, 'BATCH', 'Feed', 980.00, today - datetime.timedelta(days=6), 'Layer commercial feed mash'),
    (f1, None, 'FARM', 'Utilities', 110.00, today - datetime.timedelta(days=2), 'Electricity & irrigation bill'),
    (f2, None, 'FARM', 'Maintenance', 85.00, today - datetime.timedelta(days=3), 'Shed ventilation repairs'),
]

for farm, batch, etype, cat, amt, edate, desc in expenses_data:
    Expense.objects.get_or_create(
        farm=farm,
        batch=batch,
        expense_type=etype,
        category=cat,
        amount=amt,
        expense_date=edate,
        defaults={'description': desc}
    )

# 6. Create Sales
sales_data = [
    (f2, b2, 'EGG', 'EGG', 5000, 0.12, today - datetime.timedelta(days=2), 'Fresh Mart Wholesale', 'Bulk crate delivery'),
    (f1, b1, 'POULTRY', 'BIRD', 300, 4.80, today - datetime.timedelta(days=1), 'City Chicken Traders', 'First batch thinning'),
]

for farm, batch, stype, unit, qty, price, sdate, buyer, notes in sales_data:
    Sale.objects.get_or_create(
        farm=farm,
        batch=batch,
        sale_type=stype,
        unit=unit,
        quantity=qty,
        unit_price=price,
        sale_date=sdate,
        defaults={'buyer_name': buyer, 'notes': notes}
    )

print('SAMPLE_DATA_SUCCESS')


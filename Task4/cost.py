"""Расчёт в рублях. Все параметры сценария собраны в начале файла."""
from argparse import ArgumentParser

parser = ArgumentParser()
parser.add_argument("--minutes", type=float, default=10)
parser.add_argument("--realized", type=float, default=0.5)
parser.add_argument("--months", type=int, default=24)
args = parser.parse_args()
assert 0 <= args.realized <= 1 and args.minutes > 0 and args.months > 0
alerts, reviews, payroll = 35000, 10000, 45000000
hour = payroll / (12 * reviews * 12 / 60)
initial = (480 + 240 + 160 + 120) * 2000 + 1000 * 0.2 * hour
monthly = 4 * 3300 + (32 + 16 + 24 + 8) * 2000 + 100 * 0.2 * hour
exit_cost = 80 * 2000
for months in sorted({12, args.months}):
    base = payroll / 12 * months
    extra = initial + monthly * months + exit_cost
    capacity = reviews * (12 - args.minutes) / 60 * hour * months
    benefit = capacity * args.realized
    print(f'{months} мес. | база {base:,.0f} | проект {extra:,.0f} | полный бюджет {base+extra:,.0f}')
    print(f'На сигнал {extra/(alerts*months):.2f} | с ФОТ {(base+extra)/(alerts*months):.2f}')
    print(f'На разбор {(base+extra)/(reviews*months):.2f} | ресурс {capacity:,.0f} | эффект после затрат {benefit-extra:,.0f}')
    if args.realized:
        print(f'Нужно сэкономить {extra*60/(months*reviews*hour*args.realized):.2f} мин.')

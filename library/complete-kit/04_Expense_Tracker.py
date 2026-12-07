"""Student OS: synthetic expense tracker; no external packages."""
from decimal import Decimal, InvalidOperation
from collections import defaultdict

def summarize(rows):
    totals = defaultdict(Decimal)
    for category, amount in rows:
        try:
            value = Decimal(str(amount))
        except InvalidOperation as e:
            raise ValueError('Invalid amount') from e
        if not category.strip() or not value.is_finite() or value < 0:
            raise ValueError('Invalid expense')
        totals[category.strip().lower()] += value
    return dict(totals)

if __name__ == '__main__':
    rows = [('Food','120.50'),('Travel','60'),('Food','79.50')]
    result = summarize(rows)
    assert result == {'food': Decimal('200'), 'travel': Decimal('60')}
    try:
        summarize([('Food', '-5')])
    except ValueError:
        pass
    else:
        raise AssertionError('negative expense accepted')
    print('Category totals:', result)
    print('Grand total:', sum(result.values()))
    print('Self-tests passed. Extend with CSV input and monthly filters.')

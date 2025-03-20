import six

if six.PY2:
    from mollet_budget_loader import MolletBudgetLoader
    from mollet_payments_loader import MolletPaymentsLoader
else:
    from .mollet_budget_loader import MolletBudgetLoader
    from .mollet_payments_loader import MolletPaymentsLoader

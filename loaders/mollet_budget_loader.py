# -*- coding: UTF-8 -*-
from budget_app.models import *
from budget_app.loaders import SimpleBudgetLoader
import re

class MolletBudgetLoader(SimpleBudgetLoader):

    def parse_item(self, filename, line):
        # Type of data
        is_expense = (filename.find('gastos.csv')!=-1)
        is_actual = (filename.find('/ejecucion_')!=-1)

        # Expenses
        if is_expense:
            # Functional code
            # We got 4- or 5- digit functional codes as input, so we normalize them at 4-
            fc_code = line[2].strip()[:4]

            # XXX: For years previous to 2016 we WILL check whether we need to amend the programme code
            year = re.search('municipio/(\d+)/', filename).group(1)

            # Economic code (5 digits)
            # Item numbers are the last two digits from the economic codes (fourth and fifth digit)
            full_ec_code = line[3]
            ec_code = full_ec_code[:3]
            item_number = full_ec_code[-2:]

            # Institutional code (all income go to the root node, and all expenses come from the root node too)
            ic_code = '0'+line[1]
            ic_code = '000' # XXX: Disable for now

            # Description
            description = line[4].strip()

            # Parse amount
            amount = line[8 if is_actual else 5].strip()
            amount = self._parse_amount(amount)

            return {
                'is_expense': True,
                'is_actual': is_actual,
                'fc_code': fc_code,
                'ec_code': ec_code,
                'ic_code': ic_code,
                'item_number': item_number,
                'description': description.decode('utf-8'),
                'amount': amount
            }

        # Income
        else:
            # Economic code (5 digits)
            # On economic codes we get the first three digits
            # Item numbers are the last two digits from the economic codes (fourth and fifth digit)
            full_ec_code = line[1].strip().ljust(5, '0')[:5]
            ec_code = full_ec_code[:3]
            item_number = full_ec_code[-2:]

            # Description
            description = line[2].strip()

            # Parse amount
            amount = line[6 if is_actual else 3].strip()
            amount = self._parse_amount(amount)

            return {
                'is_expense': False,
                'is_actual': is_actual,
                'ec_code': ec_code,
                'ic_code': '000',   # Income is not broken down
                'item_number': item_number,
                'description': description,
                'amount': amount
            }

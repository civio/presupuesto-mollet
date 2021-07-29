# -*- coding: UTF-8 -*-

from budget_app.loaders import PaymentsLoader
from budget_app.models import Budget

import re


class MolletPaymentsLoader(PaymentsLoader):
    # Parse an input line into fields
    def parse_item(self, budget, line):
        policy_id = line[6][8:10]
        policy = Budget.objects.get_all_descriptions(budget.entity)['functional'][policy_id]

        description = line[8].strip()
        payee = line[7].strip()

        # Get the payee name and clean it up a bit, as some non-ASCII characters are messed up.

        return {
            'area': policy,
            'fc_code': None,
            'ec_code': None,
            'ic_code': None,
            'date': None,
            'payee': payee,
            'payee_fiscal_id': '',
            'description': description + ' (' + str(budget.year) + ')',
            'amount': self._read_english_number(line[2]),
        }

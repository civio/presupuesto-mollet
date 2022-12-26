# -*- coding: UTF-8 -*-

from budget_app.loaders import PaymentsLoader
from budget_app.models import Budget

import re


class MolletPaymentsLoader(PaymentsLoader):
    # Parse an input line into fields
    def parse_item(self, budget, line):
        full_code = line[6] if line[6]!='' else 'Multiaplicació'
        policy_id = full_code[8:10]
        policy = Budget.objects.get_all_descriptions(budget.entity)['functional'][policy_id]

        description = line[8].strip()

        # Flag items as anonymized or not, so they don't show in the list of biggest providers
        payee = line[7].strip()
        anonymized = False
        if "preu just i interessos expropiació" in description:
            payee = ('Anonimitzat' if budget.entity_id == 1 else 'Anonimizado')
            anonymized = True

        return {
            'area': policy,
            'fc_code': None,
            'ec_code': None,
            'ic_code': None,
            'date': None,
            'payee': payee,
            'payee_fiscal_id': '',
            'anonymized': anonymized,
            'description': description + ' (' + str(budget.year) + ')',
            'amount': self._read_english_number(line[2]),
        }

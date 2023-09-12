# -*- coding: UTF-8 -*-

from budget_app.loaders import PaymentsLoader
from budget_app.models import Budget

import re


class MolletPaymentsLoader(PaymentsLoader):
    # Parse an input line into fields
    def parse_item(self, budget, line):
        full_code = line[6]
        # See civio/presupuesto-management#1167 and #1202
        if full_code=='' or full_code=='Multiaplicació':
            policy_id = '99'
        else:
            policy_id = full_code[8:10]
        policy = Budget.objects.get_all_descriptions(budget.entity)['functional'][policy_id]


        # Flag items as anonymized or not, so they don't show in the list of biggest providers
        payee = line[7].strip()
        anonymized = False

        # We originally showed the description, but in January 2023 we stopped doing it
        # for data protection issues. I could remove this, but still need to think
        # how to deal with old data: we'd be losing the anonymized bit if we
        # removed the description. Leaving the code here is kind of a reminder.
        # description = line[8].strip()
        # if "preu just i interessos expropiació" in description:
        #     payee = ('Anonimitzat' if budget.entity_id == 1 else 'Anonimizado')
        #     anonymized = True

        return {
            'area': policy,
            'fc_code': None,
            'ec_code': None,
            'ic_code': None,
            'date': None,
            'payee': payee,
            'payee_fiscal_id': '',
            'anonymized': anonymized,
            'description': 'Factura ' + line[1],
            'amount': self._read_english_number(line[2]),
        }

# -*- coding: utf-8 -*-

{
    'name': "Multi-RFQ Confirm",
    'version': '17.0.1.0.0',
    'summary': "Confirm multiple RFQs and send email for each after confirmation in background.",
    'author': "Dhwani Tarwani",
    'category': 'Purchase',
    'depends': ['purchase','mail'],
    'data': [
        'views/purchase_view.xml',
    ],
    'installable': True,
    'auto_install' : False,
    'application' : False,
    'license': 'LGPL-3',
}


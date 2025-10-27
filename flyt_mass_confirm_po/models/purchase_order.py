# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Purchase(models.Model):
    
    _inherit = 'purchase.order'

    def confirm_bulk_POs(self):
        
        mail_comp_msg_obj = self.env['mail.compose.message']
        po_template = self.env.ref(
                    "purchase.email_template_edi_purchase_done",
                    raise_if_not_found=False)

        for purchase_order in self:
            if purchase_order.state not in ['done', 'cancel','purchase']:
                purchase_order.button_confirm()
                if not template:
                    raise ValueError(_("Default Mail template not exist or removed!"))
                
                context = {
                "default_res_ids" : purchase_order.ids,
                "mark_rfq_as_sent" : True,
                "default_model" : "purchase.order",
                }
                email_msg = mail_comp_msg_obj.with_context(context).create({
                    "composition_mode": "comment",
                    "template_id": po_template.id,
                    "model": "purchase.order",
                    })
                email_msg.action_send_mail()

# Copyright 2026 Simone Rubino - PyTech
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ActivityReport(models.Model):
    _inherit = "crm.activity.report"

    activity_id = fields.Many2one(
        comodel_name="mail.activity",
        readonly=True,
    )
    priority = fields.Selection(
        related="lead_id.priority",
        readonly=True,
    )
    probability = fields.Float(
        related="lead_id.probability",
        readonly=True,
    )
    activity_date_deadline = fields.Date(
        related="activity_id.date_deadline",
        readonly=True,
    )

    def _select(self):
        select = super()._select()
        select = ",".join((select, "activity.id AS activity_id"))
        return select

    def _join(self):
        join = super()._join()
        join.replace("JOIN crm_lead", "RIGHT JOIN crm_lead")
        join = "\n".join(
            (
                join,
                """
            JOIN mail_activity AS activity ON
                activity.res_model = 'crm.lead'
                AND activity.res_id = l.id
            """,
            )
        )
        return join

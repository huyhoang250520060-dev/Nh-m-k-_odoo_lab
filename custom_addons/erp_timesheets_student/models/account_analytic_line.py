from odoo import models


class AccountAnalyticLine(models.Model):
    _inherit = 'account.analytic.line'

    # Dòng giờ công dùng lại model có sẵn của Odoo.
    # Trường và kiểm tra cho MF-01/02 (KAN-28..30), MF-03/04 (KAN-34..37)
    # được thêm ở đây hoặc ở file model riêng.

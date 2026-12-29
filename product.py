from trytond.pool import PoolMeta
from trytond.model import fields, ModelSQL, ModelView
from trytond.transaction import Transaction


class ProductPosition(ModelSQL, ModelView):
    'Product Position'
    __name__ = 'product.position'

    template = fields.Many2One('product.template', 'Product Template',
        required=True, ondelete='CASCADE')
    warehouse = fields.Many2One('stock.location', 'Warehouse', required=True,
        domain=[('type', '=', 'warehouse')])
    position = fields.Char('Position')

    @classmethod
    def default_warehouse(cls):
        return Transaction().context.get('warehouse')

    def get_rec_name(self, name):
        parts = []
        if self.template:
            parts.append(self.template.rec_name)
        if self.warehouse:
            parts.append(self.warehouse.rec_name)
        return ' — '.join(parts) or super().get_rec_name(name)

    @classmethod
    def search_rec_name(cls, name, clause):
        operator = 'AND' if clause[1].startswith(('!', 'not ')) else 'OR'
        return [operator,
            ('template.rec_name', *clause[1:]),
            ('warehouse.rec_name', *clause[1:]),
            ]


class Template(metaclass=PoolMeta):
    __name__ = 'product.template'

    positions = fields.One2Many('product.position', 'template',
        'Positions')

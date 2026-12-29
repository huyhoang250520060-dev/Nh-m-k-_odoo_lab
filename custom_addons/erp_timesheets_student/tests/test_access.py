from odoo import Command
from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestTimesheetAccess(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.company_2 = cls.env['res.company'].create({'name': 'Công ty B'})

        def user(login, group, company=None):
            company = company or cls.company
            record = new_test_user(
                cls.env, login=login, groups=group,
                company_id=company.id, company_ids=[Command.set(company.ids)],
            )
            cls.env['hr.employee'].create({
                'name': login, 'user_id': record.id, 'company_id': company.id,
            })
            return record

        employee_group = 'hr_timesheet.group_hr_timesheet_user'
        cls.emp_a = user('k_emp_a', employee_group)
        cls.emp_b = user('k_emp_b', employee_group)
        cls.manager = user('k_manager', 'erp_timesheets_student.group_project_approver')
        cls.other_manager = user('k_manager_2', 'erp_timesheets_student.group_project_approver')
        cls.reporter = user('k_reporter', 'erp_timesheets_student.group_reporter')
        cls.outsider = user('k_company_b', 'erp_timesheets_student.group_reporter', cls.company_2)

        cls.project = cls.env['project.project'].create({
            'name': 'Dự án K', 'user_id': cls.manager.id, 'company_id': cls.company.id,
            'allow_timesheets': True, 'privacy_visibility': 'employees',
        })
        cls.task = cls.env['project.task'].create({'name': 'Task K', 'project_id': cls.project.id})
        cls.line_a = cls._line(cls.emp_a)
        cls.line_b = cls._line(cls.emp_b)

    @classmethod
    def _line(cls, user):
        return cls.env['account.analytic.line'].with_user(user).create({
            'name': 'Công việc', 'project_id': cls.project.id,
            'task_id': cls.task.id, 'unit_amount': 2.0,
        })

    def _visible(self, user):
        return self.env['account.analytic.line'].with_user(user).search(
            [('project_id', '=', self.project.id)])

    def test_employee_sees_only_own_lines(self):
        self.assertEqual(self._visible(self.emp_a), self.line_a)

    def test_employee_cannot_change_other_line(self):
        with self.assertRaises(AccessError):
            self.line_b.with_user(self.emp_a).write({'unit_amount': 8})
        with self.assertRaises(AccessError):
            self.line_b.with_user(self.emp_a).unlink()

    def test_manager_reads_only_own_projects(self):
        self.assertEqual(self._visible(self.manager), self.line_a | self.line_b)
        self.assertFalse(self._visible(self.other_manager))

    def test_manager_and_reporter_cannot_edit_others(self):
        for user in (self.manager, self.reporter):
            with self.assertRaises(AccessError):
                self.line_a.with_user(user).write({'unit_amount': 8})

    def test_reporter_reads_all_lines(self):
        self.assertEqual(self._visible(self.reporter), self.line_a | self.line_b)

    def test_other_company_sees_nothing(self):
        self.assertFalse(self._visible(self.outsider))

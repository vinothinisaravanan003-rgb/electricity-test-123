from django.test import TestCase
from django.urls import reverse

from django.contrib.auth.models import User

from .models import Appliance


class ApplianceListTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            password='Strong-Test-Password-9281',
        )
        self.client.force_login(self.user)

    def test_register_creates_and_logs_in_user(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'new_user',
                'email': 'new_user@example.com',
                'password1': 'Strong-Test-Password-9281',
                'password2': 'Strong-Test-Password-9281',
            },
        )

        self.assertRedirects(response, reverse('appliance_list'))
        user = User.objects.get(username='new_user')
        self.assertEqual(user.email, 'new_user@example.com')
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_registration_rejects_mismatched_passwords(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'mismatch_user',
                'email': 'mismatch@example.com',
                'password1': 'Strong-Test-Password-9281',
                'password2': 'Different-Test-Password-9281',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "password fields")
        self.assertContains(response, "didn")
        self.assertFalse(User.objects.filter(username='mismatch_user').exists())

    def test_calculates_daily_and_monthly_energy(self):
        appliance = Appliance.objects.create(
            user=self.user,
            name='Fan',
            power_rating=100,
            hours_used_per_day=5,
        )

        response = self.client.get(reverse('appliance_list'))

        appliance.refresh_from_db()
        self.assertEqual(appliance.daily_energy_consumption, 0.5)
        self.assertContains(response, 'Monthly Consumption:')
        self.assertContains(response, '15.00 kWh')
        self.assertContains(response, '0.5 kWh')
        self.assertContains(response, 'Estimated Bill:')

    def test_edit_appliance_updates_daily_consumption(self):
        appliance = Appliance.objects.create(
            user=self.user,
            name='Fan',
            power_rating=100,
            hours_used_per_day=5,
        )

        response = self.client.post(
            reverse('edit_appliance', args=[appliance.id]),
            {
                'name': 'Desk Fan',
                'power_rating': 50,
                'hours_used_per_day': 10,
            },
        )

        self.assertRedirects(response, reverse('appliance_list'))
        appliance.refresh_from_db()
        self.assertEqual(appliance.name, 'Desk Fan')
        self.assertEqual(appliance.daily_energy_consumption, 0.5)

    def test_delete_appliance(self):
        appliance = Appliance.objects.create(
            user=self.user,
            name='Fan',
            power_rating=100,
            hours_used_per_day=5,
        )

        response = self.client.post(
            reverse('delete_appliance', args=[appliance.id])
        )

        self.assertRedirects(response, reverse('appliance_list'))
        self.assertFalse(Appliance.objects.filter(id=appliance.id).exists())

    def test_monthly_report(self):
        appliance = Appliance.objects.create(
            user=self.user,
            name='Fan',
            power_rating=100,
            hours_used_per_day=5,
        )

        response = self.client.get(reverse('monthly_report'))

        self.assertEqual(response.status_code, 200)
        appliance.refresh_from_db()
        self.assertEqual(appliance.daily_energy_consumption, 0.5)
        self.assertContains(response, 'Monthly Electricity Report')
        self.assertContains(response, '15.00 kWh')
        self.assertContains(response, '1')

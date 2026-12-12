from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Profile


class LoginViewTests(TestCase):
    def setUp(self):
        self.password = "StrongPass123!"
        self.user = User.objects.create_user(
            username="alice",
            email="alice@example.com",
            password=self.password,
        )
        self.login_url = reverse("login")

    def test_login_page_renders_valid_form(self):
        response = self.client.get(self.login_url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "users/login.html")
        self.assertContains(response, '<button class="button" type="submit">Log in', html=False)
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')
        self.assertContains(response, reverse("register"))

    def test_valid_login_redirects_to_catalog_index(self):
        response = self.client.post(
            self.login_url,
            {"username": "alice", "password": self.password},
        )

        self.assertRedirects(response, reverse("catalog:index"))
        self.assertEqual(response["Location"], reverse("catalog:index"))
        self.assertNotEqual(response["Location"], reverse("login"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_invalid_login_displays_form_error(self):
        response = self.client.post(
            self.login_url,
            {"username": "alice", "password": "wrong-password"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please enter a correct username and password.")
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_login_respects_next_redirect(self):
        next_url = reverse("myapp:create_item")
        response = self.client.post(
            self.login_url,
            {"username": "alice", "password": self.password, "next": next_url},
        )

        self.assertRedirects(response, next_url)


class ProfileViewTests(TestCase):
    def setUp(self):
        self.password = "StrongPass123!"
        self.user = User.objects.create_user(
            username="profileuser",
            email="profile@example.com",
            password=self.password,
        )
        self.profile_url = reverse("profile")

    def test_profile_requires_login(self):
        response = self.client.get(self.profile_url)

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={self.profile_url}',
        )

    def test_profile_displays_authenticated_user_details(self):
        self.client.force_login(self.user)

        response = self.client.get(self.profile_url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "users/profile.html")
        self.assertContains(response, "profileuser")
        self.assertContains(response, "profile@example.com")
        self.assertContains(response, "Active")

    def test_profile_uses_default_image(self):
        self.client.force_login(self.user)

        response = self.client.get(self.profile_url)
        profile = Profile.objects.get(user=self.user)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(profile.image.name, "profile_pics/default.svg")
        self.assertContains(response, "/media/profile_pics/default.svg")

    def test_profile_link_appears_in_navigation_when_logged_in(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("catalog:index"))

        self.assertContains(response, f'href="{self.profile_url}"', html=False)


class LogoutViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="alice",
            email="alice@example.com",
            password="StrongPass123!",
        )
        self.logout_url = reverse("logout")

    def test_logout_logs_out_and_redirects_to_catalog(self):
        self.client.force_login(self.user)

        response = self.client.post(self.logout_url)

        self.assertRedirects(response, reverse("catalog:index"))
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_logout_get_displays_confirmation_template(self):
        self.client.force_login(self.user)

        response = self.client.get(self.logout_url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "users/logout.html")
        self.assertContains(response, "Log out of My App?")
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_logout_url_without_trailing_slash_is_supported(self):
        self.client.force_login(self.user)

        response = self.client.get("/logout")

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "users/logout.html")

    def test_logout_url_with_trailing_slash_is_supported(self):
        self.client.force_login(self.user)

        response = self.client.post("/logout/")

        self.assertRedirects(response, reverse("catalog:index"))
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_logout_page_shows_login_and_register_when_logged_out(self):
        response = self.client.get(reverse("catalog:index"))

        self.assertContains(response, reverse("login"))
        self.assertContains(response, reverse("register"))

    def test_logged_in_navigation_shows_logout(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("catalog:index"))

        self.assertContains(response, self.logout_url)
        self.assertContains(response, "Log out")
        self.assertContains(response, "alice")


class RegistrationViewTests(TestCase):
    def setUp(self):
        self.register_url = reverse("register")

    def test_valid_registration_redirects_to_login(self):
        response = self.client.post(
            self.register_url,
            {
                "username": "bob",
                "email": "bob@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )

        self.assertRedirects(response, reverse("login"))
        self.assertFalse(response.wsgi_request.user.is_authenticated)
        user = User.objects.get(username="bob")
        self.assertEqual(user.email, "bob@example.com")
        self.assertTrue(user.check_password("StrongPass123!"))

    def test_registration_passes_safe_next_redirect_to_login(self):
        next_url = reverse("myapp:create_item")
        response = self.client.post(
            f"{self.register_url}?next={next_url}",
            {
                "username": "carol",
                "email": "carol@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
                "next": next_url,
            },
        )

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={next_url}',
            fetch_redirect_response=False,
        )

    def test_invalid_registration_shows_errors_and_creates_no_user(self):
        response = self.client.post(
            self.register_url,
            {
                "username": "invalid user",
                "email": "not-an-email",
                "password1": "short",
                "password2": "different",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Registration failed")
        self.assertContains(response, "Enter a valid email address")
        self.assertContains(response, "The two password fields didn’t match")
        self.assertFalse(User.objects.filter(username="invalid user").exists())

    def test_duplicate_username_shows_error_and_creates_no_duplicate(self):
        User.objects.create_user(
            username="bob",
            email="bob@example.com",
            password="StrongPass123!",
        )

        response = self.client.post(
            self.register_url,
            {
                "username": "bob",
                "email": "new@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "A user with that username already exists")
        self.assertEqual(User.objects.filter(username="bob").count(), 1)

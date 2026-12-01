from allauth.account.adapter import DefaultAccountAdapter
from django.urls import reverse
from user_panel.cart.views import process_pending_cart_item
from user_panel.wishlist.views import process_pending_wishlist_item


class NoMessageAccountAdapter(DefaultAccountAdapter):
    """
    This class silences the default flash messages that django-allauth
    (the Google login library) shows after login/logout.

    Without this, allauth would show messages like "Successfully signed in as..."
    which we don't want because we handle our own messages.
    """

    def add_message(self, request, level, message_template, message_context=None, extra_tags=''):
        if 'logged_in' in message_template:
            request.session['show_google_login_modal'] = True

    def get_login_redirect_url(self, request):
        if request.user.is_authenticated:
            if process_pending_cart_item(request, request.user):
                request.session.pop('show_google_login_modal', None)
                return reverse('cart_view')
            if process_pending_wishlist_item(request, request.user):
                request.session.pop('show_google_login_modal', None)
                return reverse('wishlist:wishlist_view')
        return super().get_login_redirect_url(request)

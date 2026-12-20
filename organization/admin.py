from django.contrib import admin

from helpers.models import AllFieldModelAdmin
from userprofile.models import UserProfile

from .models import Organization


class OrganizationAdmin(AllFieldModelAdmin):
    M2M_WIDGET_FIELD = 'members'
    M2M_OTHER_MODEL = UserProfile

admin.site.register(Organization, OrganizationAdmin)

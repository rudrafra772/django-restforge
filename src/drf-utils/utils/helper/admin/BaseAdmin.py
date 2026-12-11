from .date_time_range_filter import DateTimeRangeFilter
from django.contrib import admin


class BaseAdminModel(admin.ModelAdmin):
    """Common admin configuration for models inheriting from BaseModel."""

    base_list_display = ('created_at', 'updated_at', 'created_by', 'updated_by', 'is_deleted',)
    base_list_filter = (
        'is_deleted',
        ('created_at', DateTimeRangeFilter),
        ('updated_at', DateTimeRangeFilter),
    )
    ordering = ('-created_at',)
    base_readonly_fields = ('created_at', 'updated_at', 'created_by', 'updated_by')

    base_fieldsets = (
        ('Status', {
            'fields': ('is_deleted',),
        }),
        ('Activity', {
            'fields': ('created_at', 'updated_at', 'created_by', 'updated_by'),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        return (*self.readonly_fields, *self.base_readonly_fields)
    
    def get_fieldsets(self, request, obj=None):
        excluded_fields = {
            "is_deleted",
            "created_at",
            "updated_at",
            'created_by',
            'updated_by'
        }

        fieldsets = [
            (
                title,
                {
                    **options,
                    "fields": tuple(
                        field
                        for field in options["fields"]
                        if field not in excluded_fields
                    ),
                },
            )
            for title, options in super().get_fieldsets(request, obj)
        ]

        # Remove empty fieldsets after excluding the fields.
        fieldsets = [
            (title, options)
            for title, options in fieldsets
            if options["fields"]
        ]

        for base_title, base_options in self.base_fieldsets:
            base_fields = base_options["fields"]

            for index, (title, options) in enumerate(fieldsets):
                if title == base_title:
                    existing_fields = options["fields"]
                    missing_fields = tuple(
                        field
                        for field in base_fields
                        if field not in existing_fields
                    )

                    fieldsets[index] = (
                        title,
                        {
                            **options,
                            "fields": (*existing_fields, *missing_fields),
                        },
                    )
                    break
            else:
                fieldsets.append((base_title, {"fields": base_fields}))

        return tuple(fieldsets)
    
    def get_list_display(self, request):
        return ('id', *self.list_display, *self.base_list_display,)

    def get_list_filter(self, request):
        return (*self.base_list_filter, *self.list_filter)

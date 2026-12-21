app_name = "argentina_compliance"
app_title = "Argentina Compliance"
app_publisher = "Finbyz Tech Pvt Ltd"
app_description = "Argentina Compliance "
app_email = "info@finbyz.tech"
app_license = "GPL-3.0"



# hooks.py

after_install = "argentina_compliance.argentina_compliance.install.after_install"
before_uninstall = "argentina_compliance.argentina_compliance.uninstall.before_uninstall"
# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "argentina_compliance",
# 		"logo": "/assets/argentina_compliance/logo.png",
# 		"title": "Argentina Compliance",
# 		"route": "/argentina_compliance",
# 		"has_permission": "argentina_compliance.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/argentina_compliance/css/argentina_compliance.css"
# app_include_js = "/assets/argentina_compliance/js/argentina_compliance.js"
app_include_js = ["https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"]

# include js, css files in header of web template
# web_include_css = "/assets/argentina_compliance/css/argentina_compliance.css"
# web_include_js = "/assets/argentina_compliance/js/argentina_compliance.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "argentina_compliance/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
    "Sales Invoice" : "public/js/doctype_js/sales_invoice.js",
    "AFIP Setting": "public/js/doctype_js/afip_setting.js"
}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "argentina_compliance/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "argentina_compliance.utils.jinja_methods",
# 	"filters": "argentina_compliance.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "argentina_compliance.install.before_install"
# after_install = "argentina_compliance.install.after_instdall"

# Uninstallation
# ------------

# before_uninstall = "argentina_compliance.uninstall.before_uninstall"
# after_uninstall = "argentina_compliance.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "argentina_compliance.utils.before_app_install"
# after_app_install = "argentina_compliance.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "argentina_compliance.utils.before_app_uninstall"
# after_app_uninstall = "argentina_compliance.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "argentina_compliance.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
	# "*": {
	# 	"on_update": "method",
	# 	"on_cancel": "method",
	# 	"on_trash": "method"
	# }  
# }
doc_events = {
    "Sales Invoice": {
        "validate": "argentina_compliance.argentina_compliance.doc_events.sales_invoice.validate_tax_id",
        "on_submit": "argentina_compliance.argentina_compliance.doc_events.sales_invoice.validate_tax_id_on_submit",
        
    }
}

# Scheduled Tasks
# ---------------

scheduler_events = {
# 	"all": [
# 		"argentina_compliance.tasks.all"
# 	],
# 	"daily": [
# 		"argentina_compliance.tasks.daily"
# 	],
# 	"hourly": [
# 		"argentina_compliance.tasks.hourly"
# 	],
# 	"weekly": [
# 		"argentina_compliance.tasks.weekly"
# 	],
# 	"monthly": [
# 		"argentina_compliance.tasks.monthly"
# 	],
		"cron": {
			"0 */12 * * *": [
				"argentina_compliance.argentina_compliance.doc_events.afip_token.renew_all_afip_tokens"
			]
		}
}

# Testing
# -------

# before_tests = "argentina_compliance.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "argentina_compliance.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "argentina_compliance.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["argentina_compliance.utils.before_request"]
# after_request = ["argentina_compliance.utils.after_request"]

# Job Events
# ----------
# before_job = ["argentina_compliance.utils.before_job"]
# after_job = ["argentina_compliance.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"argentina_compliance.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

fixtures = [
    {
        "dt": "Custom Field",
        "filters": {"module": ["in", ["Argentina Compliance"]]},
    }
]


# Apps screen tile (added Dec 2026, FinByz logo set)
add_to_apps_screen = [
	{
		"name": "argentina_compliance",
		"logo": "/assets/argentina_compliance/images/argentina_compliance-logo.svg",
		"title": "Argentina Compliance",
		"route": "/app/argentina-integration",
	}
]

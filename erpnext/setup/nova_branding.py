import frappe

NOVA_MARK = "/assets/erpnext/images/nova/nova-mark.png"

# Logos shipped by Frappe apps; a Navbar Settings logo equal to one of these (or empty) is
# replaced with the Nova logo. A logo uploaded by an admin is left alone.
STOCK_LOGOS = (
	"",
	"/assets/frappe/images/frappe-framework-logo.svg",
	"/assets/erpnext/images/erpnext-logo.svg",
	"/assets/hrms/images/frappe-hr-logo.svg",
)


def apply_nova_branding():
	"""Show the Nova logo on the login page and desk navbar.

	Frappe's `get_app_logo()` only honours `app_logo_url` hooks when exactly two apps declare
	one; with frappe + erpnext + hrms it falls back to the Frappe logo. Navbar Settings takes
	precedence over the hooks, so the Nova logo is set there.
	"""
	current = frappe.db.get_single_value("Navbar Settings", "app_logo") or ""
	if current in STOCK_LOGOS and current != NOVA_MARK:
		frappe.db.set_single_value("Navbar Settings", "app_logo", NOVA_MARK)
		frappe.clear_cache(doctype="Navbar Settings")

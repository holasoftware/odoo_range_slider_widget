{
    "name": "Range Slider Widget",
    "summary": "Adds a slider widget for float fields",
    "category": "web",
    "version": "18.0.1.0.0",
    "author": "Miguel Martinez Lopez",
    "license": "Other OSI approved licence",
    "website": "https://github.com/holasoftware/odoo_range_slider_widget",
    "images": ["static/description/main_screenshot.png"],
    "depends": ["web"],
    "assets": {
        "web.assets_backend": [
            "web_widget_range_slider/static/src/js/slider.esm.js",
            "web_widget_range_slider/static/src/xml/slider.xml",
        ]
    },
    "auto_install": False,
    "installable": True,
    "maintainers": ["miguel-martinez-lopez"],
}

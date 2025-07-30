from jinja2 import Template

def roles_list(roles):
    return [role.name for role in roles]

def format_report(html_template_path, data):
    with open(html_template_path) as file:
        template = Template(file.read())
        return template.render(data=data)

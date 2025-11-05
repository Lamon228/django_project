from django.http import HttpResponse

def about_me(request):
    html = """
    <html>
    <body>
        <h2>Інформація про мене</h2>
        <table border="1" cellpadding="8">
            <tr><th>Поле</th><th>Дані</th></tr>
            <tr><td>Прізвище</td><td>Вовченко</td></tr>
            <tr><td>Ім'я</td><td>Дмитро</td></tr>
            <tr><td>Група</td><td>ІТ-32</td></tr>
            <tr><td>Спеціальність</td><td>Комп'ютерні науки</td></tr>
        </table>
    </body>
    </html>
    """
    return HttpResponse(html)

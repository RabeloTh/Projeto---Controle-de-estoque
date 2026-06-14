# App `saida` — Instruções de Integração

## 1. Copiar a pasta
Coloque a pasta `saida/` dentro do seu projeto, no mesmo nível de `entrada/` e `produto/`.

## 2. Registrar o app no settings.py
Abra `conf/settings.py` e adicione `'saida'` em INSTALLED_APPS:

```python
INSTALLED_APPS = [
    ...
    'produto',
    'entrada',
    'saida',   # <-- adicionar esta linha
]
```

## 3. Registrar as URLs no urls.py principal
Abra o `conf/urls.py` (ou onde estiver o urls.py raiz) e inclua:

```python
from django.urls import path, include

urlpatterns = [
    ...
    path('', include('saida.urls')),   # <-- adicionar esta linha
]
```

## 4. Criar a migration e migrar
No terminal, na raiz do projeto:

```bash
python manage.py makemigrations saida
python manage.py migrate
```

## 5. Adicionar link no menu (base.html)
No seu template `base.html`, adicione um link para as saídas:

```html
<a href="{% url 'saida:list_saida' %}">Saídas</a>
<a href="{% url 'saida:new_saida' %}">Nova Saída</a>
```

## 6. Copiar os templates
Coloque os arquivos `list_saida.html` e `form_saida.html` na pasta de templates
do projeto (o mesmo lugar onde estão `list_entrada.html`, `form_entrada.html`, etc).

---

## Como funciona a validação de estoque

- **Nova saída**: verifica se `quantidade solicitada <= produto.quantidade`
  - Se não tiver estoque suficiente, exibe erro no formulário
  - Se tiver, debita do estoque e salva a saída

- **Editar saída**: devolve a quantidade antiga ao estoque e debita a nova quantidade

- **Excluir saída**: devolve a quantidade ao estoque automaticamente

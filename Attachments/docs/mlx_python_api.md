# MiniLibX - Documentazione API Python

## Indice

1. [Setup e inizializzazione](#setup-e-inizializzazione)
2. [Finestre](#finestre)
3. [Disegno diretto](#disegno-diretto)
4. [Immagini](#immagini)
5. [Event loop e hook](#event-loop-e-hook)
6. [Hook generico (mlx_hook)](#hook-generico)
7. [Funzioni mouse extra](#funzioni-mouse-extra)
8. [Funzioni tastiera extra](#funzioni-tastiera-extra)
9. [Schermo](#schermo)
10. [Sincronizzazione](#sincronizzazione)
11. [Gestione colori](#gestione-colori)
12. [Esempio completo](#esempio-completo)
13. [Note importanti](#note-importanti)

---

## Setup e inizializzazione

```python
from mlx import Mlx

mlx = Mlx()
mlx_ptr = mlx.mlx_init()
```

La classe `Mlx` carica automaticamente la libreria C condivisa `libmlx.so` dalla stessa directory del modulo. Tutti i metodi sono chiamati sull'istanza `mlx`.

### `mlx.mlx_init()`

Inizializza la connessione con il sistema grafico.

- **Ritorna:** un identificatore opaco (`mlx_ptr`) da passare a quasi tutte le altre funzioni. Ritorna `None` in caso di errore.

### `mlx.mlx_release(mlx_ptr)`

Chiude la connessione e libera le risorse.

- **Parametri:**
  - `mlx_ptr` — identificatore restituito da `mlx_init()`
- **Ritorna:** `int`

---

## Finestre

### `mlx.mlx_new_window(mlx_ptr, width, height, title)`

Crea una nuova finestra.

- **Parametri:**
  - `mlx_ptr` — identificatore connessione
  - `width` (`int`) — larghezza in pixel
  - `height` (`int`) — altezza in pixel
  - `title` (`str`) — titolo della finestra (la conversione a bytes è gestita automaticamente)
- **Ritorna:** un identificatore finestra (`win_ptr`), oppure `None` in caso di errore.

```python
win_ptr = mlx.mlx_new_window(mlx_ptr, 800, 600, "La mia finestra")
```

### `mlx.mlx_clear_window(mlx_ptr, win_ptr)`

Riempie la finestra di nero.

- **Ritorna:** `int`

### `mlx.mlx_destroy_window(mlx_ptr, win_ptr)`

Distrugge la finestra.

- **Ritorna:** `int`

---

## Disegno diretto

### `mlx.mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)`

Disegna un singolo pixel nella finestra.

- **Parametri:**
  - `x`, `y` (`int`) — coordinate (origine in alto a sinistra)
  - `color` (`int`) — colore codificato come intero BGRA (vedi [Gestione colori](#gestione-colori))
- **Ritorna:** `int`

> **Nota:** questa funzione è lenta. Per prestazioni migliori, usare le immagini.

```python
mlx.mlx_pixel_put(mlx_ptr, win_ptr, 100, 50, 0xFF0000FF)  # rosso opaco
```

### `mlx.mlx_string_put(mlx_ptr, win_ptr, x, y, color, string)`

Disegna una stringa di testo nella finestra.

- **Parametri:**
  - `x`, `y` (`int`) — coordinate
  - `color` (`int`) — colore del testo
  - `string` (`str`) — il testo da visualizzare (la conversione a bytes è gestita automaticamente)
- **Ritorna:** `int`

```python
mlx.mlx_string_put(mlx_ptr, win_ptr, 10, 20, 0xFFFFFFFF, "Ciao!")
```

---

## Immagini

Le immagini permettono di manipolare pixel in memoria e poi visualizzarli nella finestra in un colpo solo, molto più efficiente di `mlx_pixel_put`.

### `mlx.mlx_new_image(mlx_ptr, width, height)`

Crea una nuova immagine in memoria.

- **Parametri:**
  - `width`, `height` (`int`) — dimensioni dell'immagine
- **Ritorna:** un identificatore immagine (`img_ptr`), oppure `None` in caso di errore.

```python
img_ptr = mlx.mlx_new_image(mlx_ptr, 800, 600)
```

### `mlx.mlx_get_data_addr(img_ptr)`

Restituisce i dati grezzi dell'immagine per la manipolazione diretta dei pixel.

> **Differenza dall'API C:** in Python non si passano puntatori; la funzione ritorna direttamente una **tupla**.

- **Parametri:**
  - `img_ptr` — identificatore immagine
- **Ritorna:** `(data, bits_per_pixel, size_line, format)`
  - `data` — `memoryview` di tipo `'B'` (bytes unsigned) contenente i pixel dell'immagine. Modificabile in-place.
  - `bits_per_pixel` (`int`) — bit per pixel (tipicamente 32)
  - `size_line` (`int`) — byte per riga dell'immagine
  - `format` (`int`) — `0` = B8G8R8A8, `1` = A8R8G8B8

```python
data, bpp, size_line, fmt = mlx.mlx_get_data_addr(img_ptr)

# Scrivere un pixel rosso opaco alla posizione (x, y):
x, y = 100, 50
offset = y * size_line + x * (bpp // 8)
data[offset + 0] = 0      # Blue
data[offset + 1] = 0      # Green
data[offset + 2] = 255    # Red
data[offset + 3] = 255    # Alpha
```

### `mlx.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, x, y)`

Visualizza un'immagine nella finestra alla posizione (*x*, *y*).

- **Ritorna:** `int`

### `mlx.mlx_xpm_file_to_image(mlx_ptr, filename)`

Carica un file XPM come immagine.

> **Differenza dall'API C:** ritorna una **tupla** invece di richiedere puntatori per width/height.

- **Parametri:**
  - `filename` (`str`) — percorso del file XPM
- **Ritorna:** `(img_ptr, width, height)` — `img_ptr` è `None` in caso di errore.

```python
img, w, h = mlx.mlx_xpm_file_to_image(mlx_ptr, "sprite.xpm")
```

### `mlx.mlx_png_file_to_image(mlx_ptr, filename)`

Carica un file PNG come immagine.

> **Differenza dall'API C:** ritorna una **tupla** invece di richiedere puntatori per width/height.

- **Parametri:**
  - `filename` (`str`) — percorso del file PNG
- **Ritorna:** `(img_ptr, width, height)` — `img_ptr` è `None` in caso di errore.

```python
img, w, h = mlx.mlx_png_file_to_image(mlx_ptr, "texture.png")
```

### `mlx.mlx_destroy_image(mlx_ptr, img_ptr)`

Distrugge un'immagine e libera la memoria associata.

- **Ritorna:** `int`

---

## Event loop e hook

### `mlx.mlx_loop(mlx_ptr)`

Avvia il loop infinito degli eventi. La funzione **non ritorna** fino a che non viene chiamato `mlx_loop_exit`.

> **Attenzione:** durante `mlx_loop`, Python non può intercettare `Ctrl+C`. Usa `Ctrl+\` per terminare il programma.

### `mlx.mlx_loop_exit(mlx_ptr)`

Termina il loop degli eventi.

### `mlx.mlx_key_hook(win_ptr, callback, param)`

Registra una callback per l'evento "tasto rilasciato" su una finestra.

- **Parametri:**
  - `win_ptr` — identificatore finestra
  - `callback` — funzione Python, oppure `None` per rimuovere l'hook
  - `param` — oggetto Python passato alla callback ad ogni invocazione
- **Firma della callback:**

```python
def on_key(keycode, param):
    print(f"Tasto rilasciato: {keycode}")
```

### `mlx.mlx_mouse_hook(win_ptr, callback, param)`

Registra una callback per il click del mouse su una finestra.

- **Firma della callback:**

```python
def on_mouse(button, x, y, param):
    print(f"Click bottone {button} a ({x}, {y})")
```

### `mlx.mlx_expose_hook(win_ptr, callback, param)`

Registra una callback per l'evento "expose" (ridisegno) su una finestra.

> Nota: su Wayland-Vulkan e MacOS questo evento non viene mai generato.

- **Firma della callback:**

```python
def on_expose(param):
    print("Finestra da ridisegnare")
```

### `mlx.mlx_loop_hook(mlx_ptr, callback, param)`

Registra una callback chiamata continuamente quando non ci sono eventi in coda. Non è legata a una specifica finestra.

- **Firma della callback:**

```python
def on_idle(param):
    pass  # aggiorna animazioni, ecc.
```

Per tutte le hook: passare `callback=None` rimuove l'hook registrato.

---

## Hook generico

### `mlx.mlx_hook(win_ptr, x_event, x_mask, callback, param)`

Registra una callback per un evento X11 generico. La firma della callback dipende dal tipo di evento:

| `x_event` | Evento | Firma callback |
|---|---|---|
| 2 | Key press | `callback(keycode, param)` |
| 3 | Key release | `callback(keycode, param)` |
| 4 | Mouse button press | `callback(button, x, y, param)` |
| 5 | Mouse button release | `callback(button, x, y, param)` |
| 6 | Mouse motion | `callback(x, y, param)` |
| altro | Generico | `callback(param)` |

```python
# Esempio: intercettare la pressione di un tasto (non il rilascio)
def on_key_press(keycode, param):
    if keycode == 65307:  # ESC su molte tastiere
        mlx.mlx_loop_exit(param)

mlx.mlx_hook(win_ptr, 2, 0, on_key_press, mlx_ptr)
```

Passare `callback=None` rimuove l'hook.

---

## Funzioni mouse extra

### `mlx.mlx_mouse_hide(mlx_ptr)`

Nasconde il cursore del mouse.

### `mlx.mlx_mouse_show(mlx_ptr)`

Mostra il cursore del mouse.

### `mlx.mlx_mouse_move(mlx_ptr, x, y)`

Sposta il cursore alla posizione (*x*, *y*).

### `mlx.mlx_mouse_get_pos(mlx_ptr)`

Restituisce la posizione attuale del mouse.

> **Differenza dall'API C:** ritorna una **tupla**.

- **Ritorna:** `(return_value, x, y)`

```python
ret, x, y = mlx.mlx_mouse_get_pos(mlx_ptr)
```

---

## Funzioni tastiera extra

### `mlx.mlx_do_key_autorepeatoff(mlx_ptr)`

Disattiva l'auto-repeat della tastiera.

### `mlx.mlx_do_key_autorepeaton(mlx_ptr)`

Riattiva l'auto-repeat della tastiera (è il default).

---

## Schermo

### `mlx.mlx_get_screen_size(mlx_ptr)`

Restituisce le dimensioni dello schermo.

> **Differenza dall'API C:** ritorna una **tupla**.

- **Ritorna:** `(return_value, width, height)`

```python
ret, w, h = mlx.mlx_get_screen_size(mlx_ptr)
print(f"Schermo: {w}x{h}")
```

---

## Sincronizzazione

### `mlx.mlx_do_sync(mlx_ptr)`

Forza l'invio dei comandi grafici pendenti al sistema. Non garantisce che siano stati processati al ritorno.

### `mlx.mlx_sync(mlx_ptr, cmd, img_or_win_ptr)`

Controllo fine della sincronizzazione. I comandi disponibili sono accessibili come costanti della classe:

| Costante | Valore | Parametro `img_or_win_ptr` |
|---|---|---|
| `Mlx.SYNC_IMAGE_WRITABLE` | 1 | identificatore immagine |
| `Mlx.SYNC_WIN_FLUSH` | 2 | identificatore finestra |
| `Mlx.SYNC_WIN_COMPLETED` | 3 | identificatore finestra |

```python
mlx.mlx_sync(mlx_ptr, Mlx.SYNC_WIN_FLUSH, win_ptr)
```

---

## Gestione colori

I colori sono interi a 32 bit con 4 canali (8 bit ciascuno). Il layout in memoria dipende dal formato:

**Formato 0 (B8G8R8A8) — il più comune:**

```
Byte:    | B | G | R | A |
Offset:    0   1   2   3
```

Per costruire un colore come intero (little-endian):

```python
def make_color(r, g, b, a=255):
    return b | (g << 8) | (r << 16) | (a << 24)

rosso   = make_color(255, 0, 0)       # 0xFF0000FF
verde   = make_color(0, 255, 0)       # 0xFF00FF00
blu     = make_color(0, 0, 255)       # 0xFFFF0000
bianco  = make_color(255, 255, 255)   # 0xFFFFFFFF
```

Per scrivere direttamente nel buffer dell'immagine (byte per byte):

```python
data, bpp, size_line, fmt = mlx.mlx_get_data_addr(img_ptr)
byte_per_pixel = bpp // 8

def put_pixel(data, x, y, r, g, b, a=255):
    offset = y * size_line + x * byte_per_pixel
    data[offset + 0] = b      # Blue
    data[offset + 1] = g      # Green
    data[offset + 2] = r      # Red
    data[offset + 3] = a      # Alpha
```

---

## Esempio completo

```python
from mlx import Mlx

def main():
    mlx = Mlx()
    mlx_ptr = mlx.mlx_init()
    if not mlx_ptr:
        print("Errore: impossibile inizializzare MiniLibX")
        return

    win_ptr = mlx.mlx_new_window(mlx_ptr, 800, 600, "Esempio MiniLibX Python")

    # Crea un'immagine e disegna un gradiente
    img_ptr = mlx.mlx_new_image(mlx_ptr, 800, 600)
    data, bpp, size_line, fmt = mlx.mlx_get_data_addr(img_ptr)
    bytes_pp = bpp // 8

    for y in range(600):
        for x in range(800):
            offset = y * size_line + x * bytes_pp
            data[offset + 0] = x % 256          # Blue
            data[offset + 1] = y % 256          # Green
            data[offset + 2] = (x + y) % 256    # Red
            data[offset + 3] = 255              # Alpha (opaco)

    mlx.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, 0, 0)

    # Hook: ESC per uscire
    def on_key(keycode, param):
        if keycode == 65307:  # ESC
            mlx.mlx_loop_exit(param)

    mlx.mlx_key_hook(win_ptr, on_key, mlx_ptr)

    # Avvia il loop (bloccante)
    mlx.mlx_loop(mlx_ptr)

    # Cleanup
    mlx.mlx_destroy_image(mlx_ptr, img_ptr)
    mlx.mlx_destroy_window(mlx_ptr, win_ptr)
    mlx.mlx_release(mlx_ptr)

if __name__ == "__main__":
    main()
```

---

## Note importanti

- **Solo Linux:** il wrapper Python carica `libmlx.so`, quindi funziona solo su sistemi dove la libreria C è stata compilata (Linux con XCB/Vulkan).
- **Ctrl+C non funziona** durante `mlx_loop()`. Usa `Ctrl+\` (SIGQUIT) per terminare, oppure registra un hook sul tasto ESC per chiamare `mlx_loop_exit()`.
- **Differenze dall'API C:** le funzioni C che restituiscono valori tramite puntatori (`mlx_get_data_addr`, `mlx_xpm_file_to_image`, `mlx_png_file_to_image`, `mlx_mouse_get_pos`, `mlx_get_screen_size`) in Python ritornano **tuple**.
- **`mlx_xpm_to_image`** (da dati XPM in memoria) non è disponibile nel wrapper Python.
- Le stringhe (`title`, `filename`, `string`) vengono convertite automaticamente in bytes UTF-8; passa normali stringhe Python.

---

*Basato sul wrapper Python MiniLibX v2.2 — Copyright Olivier Crouzet, 2002-2025*

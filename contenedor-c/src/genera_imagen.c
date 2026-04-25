/*
 * genera_imagen.c
 * Genera una imagen en formato JPG usando libjpeg.
 * La imagen es un gradiente RGB de 640x480 px.
 */

#include <stdio.h>
#include <stdlib.h>
#include <jpeglib.h>

#define WIDTH    640
#define HEIGHT   480
#define QUALITY  90

int main(void) {
    unsigned char *imagen = malloc(WIDTH * HEIGHT * 3);
    if (!imagen) {
        fprintf(stderr, "Error: no se pudo reservar memoria.\n");
        return 1;
    }

    for (int y = 0; y < HEIGHT; y++) {
        for (int x = 0; x < WIDTH; x++) {
            int idx = (y * WIDTH + x) * 3;
            imagen[idx + 0] = (unsigned char)(x * 255 / WIDTH);
            imagen[idx + 1] = (unsigned char)(y * 255 / HEIGHT);
            imagen[idx + 2] = (unsigned char)(255 - x * 255 / WIDTH);
        }
    }

    struct jpeg_compress_struct cinfo;
    struct jpeg_error_mgr       jerr;

    FILE *archivo = fopen("output/imagen_generada.jpg", "wb");
    if (!archivo) {
        fprintf(stderr, "Error: no se puede crear output/imagen_generada.jpg\n");
        free(imagen);
        return 1;
    }

    cinfo.err = jpeg_std_error(&jerr);
    jpeg_create_compress(&cinfo);
    jpeg_stdio_dest(&cinfo, archivo);

    cinfo.image_width      = WIDTH;
    cinfo.image_height     = HEIGHT;
    cinfo.input_components = 3;
    cinfo.in_color_space   = JCS_RGB;

    jpeg_set_defaults(&cinfo);
    jpeg_set_quality(&cinfo, QUALITY, TRUE);
    jpeg_start_compress(&cinfo, TRUE);

    JSAMPROW fila[1];
    while (cinfo.next_scanline < cinfo.image_height) {
        fila[0] = &imagen[cinfo.next_scanline * WIDTH * 3];
        jpeg_write_scanlines(&cinfo, fila, 1);
    }

    jpeg_finish_compress(&cinfo);
    jpeg_destroy_compress(&cinfo);
    fclose(archivo);
    free(imagen);

    printf("Imagen generada: output/imagen_generada.jpg\n");
    printf("Resolucion: %dx%d px | Calidad: %d%%\n", WIDTH, HEIGHT, QUALITY);
    return 0;
}
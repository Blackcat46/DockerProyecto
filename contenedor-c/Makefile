#==============================================================================
# CONFIGURACIÓN DE RUTAS
#==============================================================================
CC      := gcc
CFLAGS  := -Wall -O2

SRC_DIR    := src
OBJ_DIR    := obj
BIN_DIR    := bin
OUT_DIR    := output

APP     := $(BIN_DIR)/genera_imagen
SOURCES := $(wildcard $(SRC_DIR)/*.c)
OBJECTS := $(SOURCES:$(SRC_DIR)/%.c=$(OBJ_DIR)/%.o)

IMAGE_FILE := $(OUT_DIR)/imagen_generada.jpg

#==============================================================================
# REGLAS DE EJECUCIÓN
#==============================================================================
all: prepare $(APP) run show_info

.PHONY: all prepare run clean show_info

prepare:
	@mkdir -p $(OBJ_DIR) $(BIN_DIR) $(OUT_DIR)

$(OBJ_DIR)/%.o: $(SRC_DIR)/%.c
	@echo " [CC] $< -> $@"
	@$(CC) $(CFLAGS) -c $< -o $@ -ljpeg

$(APP): $(OBJECTS)
	@echo " [LD] Creando binario: $@"
	@$(CC) $(CFLAGS) $(OBJECTS) -o $@ -ljpeg

run: $(APP)
	@echo " [RUN] Generando imagen JPG..."
	@./$(APP)

show_info:
	@echo "-------------------------------------------------------"
	@echo "Proceso finalizado."
	@echo "Binario  : $(APP)"
	@echo "Imagen   : $(IMAGE_FILE)"
	@echo "-------------------------------------------------------"

clean:
	@echo " [CLEAN] Borrando carpetas generadas..."
	@rm -rf $(OBJ_DIR) $(BIN_DIR) $(OUT_DIR)
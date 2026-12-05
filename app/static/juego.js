const contenedorJuego = document.getElementById("juego");

if (contenedorJuego) {
  const actividadId = Number(contenedorJuego.dataset.actividadId);
  const titulo = document.getElementById("titulo-actividad");
  const progreso = document.getElementById("progreso-preguntas");
  const enunciado = document.getElementById("enunciado-pregunta");
  const opciones = document.getElementById("opciones-pregunta");
  const retroalimentacion = document.getElementById("retroalimentacion");
  const resultadoFinal = document.getElementById("resultado-final");
  const resumenFinal = document.getElementById("resumen-final");
  const estrellasGanadas = document.getElementById("estrellas-ganadas");
  const errorJuego = document.getElementById("error-juego");
  let preguntas = [];
  let indicePregunta = 0;
  let aciertos = 0;
  let inicio;

  function mostrarError(mensaje) {
    errorJuego.textContent = mensaje;
  }

  function mostrarPregunta() {
    const pregunta = preguntas[indicePregunta];
    progreso.textContent = `Pregunta ${indicePregunta + 1} de ${preguntas.length}`;
    enunciado.textContent = pregunta.enunciado;
    retroalimentacion.textContent = "";
    opciones.replaceChildren();

    for (const opcion of pregunta.opciones) {
      const boton = document.createElement("button");
      boton.className = "boton boton-opcion";
      boton.type = "button";
      boton.textContent = opcion;
      boton.addEventListener("click", () => enviarRespuesta(pregunta.id, opcion));
      opciones.append(boton);
    }
  }

  async function terminarActividad() {
    progreso.textContent = "Actividad terminada";
    enunciado.textContent = "";
    opciones.replaceChildren();
    retroalimentacion.textContent = "";
    try {
      const duracionSegundos = Math.floor((Date.now() - inicio) / 1000);
      const respuesta = await fetch("/api/intentos", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          actividad_id: actividadId,
          aciertos,
          total: preguntas.length,
          duracion_segundos: duracionSegundos,
        }),
      });
      if (!respuesta.ok) throw new Error(`Error al guardar el intento: ${respuesta.status}`);

      const intento = await respuesta.json();
      resultadoFinal.hidden = false;
      resumenFinal.textContent =
        `¡Terminaste! Acertaste ${intento.aciertos} de ${intento.total}.`;
      const nombreEstrella = intento.estrellas === 1 ? "estrella" : "estrellas";
      estrellasGanadas.textContent =
        `Ganaste ${intento.estrellas} ${nombreEstrella}: ${"★".repeat(intento.estrellas)}`;
    } catch (error) {
      console.error(error);
      mostrarError("No se pudo guardar tu intento. Inténtalo de nuevo.");
    }
  }

  async function enviarRespuesta(preguntaId, respuesta) {
    for (const boton of opciones.querySelectorAll("button")) boton.disabled = true;
    try {
      const resultado = await fetch(`/api/actividades/${actividadId}/respuestas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pregunta_id: preguntaId, respuesta }),
      });
      if (!resultado.ok) throw new Error(`Error al revisar la respuesta: ${resultado.status}`);

      const datos = await resultado.json();
      if (datos.correcta) {
        aciertos += 1;
        retroalimentacion.textContent = "¡Muy bien!";
      } else {
        retroalimentacion.textContent = `La respuesta correcta es ${datos.respuesta_correcta}.`;
      }

      const botonSiguiente = document.createElement("button");
      botonSiguiente.className = "boton boton-principal";
      botonSiguiente.type = "button";
      botonSiguiente.textContent =
        indicePregunta === preguntas.length - 1 ? "Ver resultado" : "Siguiente";
      botonSiguiente.addEventListener("click", () => {
        indicePregunta += 1;
        if (indicePregunta === preguntas.length) {
          terminarActividad();
        } else {
          mostrarPregunta();
        }
      });
      opciones.append(botonSiguiente);
    } catch (error) {
      console.error(error);
      mostrarError("No se pudo revisar la respuesta. Vuelve a elegir una opción.");
      for (const boton of opciones.querySelectorAll("button")) boton.disabled = false;
    }
  }

  async function cargarActividad() {
    try {
      const respuesta = await fetch(`/api/actividades/${actividadId}/jugar`);
      if (!respuesta.ok) throw new Error(`Error al cargar la actividad: ${respuesta.status}`);

      const actividad = await respuesta.json();
      titulo.textContent = actividad.titulo;
      preguntas = actividad.preguntas;
      if (preguntas.length === 0) {
        progreso.textContent = "Esta actividad todavía no tiene preguntas.";
        return;
      }
      inicio = Date.now();
      mostrarPregunta();
    } catch (error) {
      console.error(error);
      mostrarError("No se pudo cargar la actividad. Vuelve a intentarlo más tarde.");
    }
  }

  cargarActividad();
}

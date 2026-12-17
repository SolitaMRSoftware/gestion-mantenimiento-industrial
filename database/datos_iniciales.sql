--
-- PostgreSQL database dump
--

\restrict WzRYoXrv4Opufs7GwToHhBqdocxvmxBMg3UecRmLcr8s9A047PWTqXkgo5YMBxF

-- Dumped from database version 18.3
-- Dumped by pg_dump version 18.3

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: sectores; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.sectores (id, nombre_sector, descripcion, responsable) FROM stdin;
2	Molienda	Procesamiento del mineral mediante molinos para reducir su granulometría	Laura Pérez
3	Transporte	Traslado de mineral mediante cintas transportadoras y otros equipos	Martín López
4	Energía	Gestión y mantenimiento de los sistemas eléctricos y de generación	Ana Torres
5	Bombeo y servicios auxiliares	Operación y mantenimiento de bombas y sistemas auxiliares de agua	Diego Ruiz
9	Bombeo	Mantenimiento de bombas	Ana Torres
11	Mantenimiento mecánico	Mantenimiento preventivo y correctivo de equipos mecánicos	Roberto Gómez
12	Mantenimiento eléctrico	Mantenimiento preventivo y correctivo de instalaciones eléctricas	Laura Fernández
1	Trituración	Reducción del tamaño del mineral mediante molienda	Laura Fernández
\.


--
-- Data for Name: equipos; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.equipos (id, codigo_equipo, nombre_equipo, tipo_equipo, fecha_incorporacion, sector_id) FROM stdin;
1	TR-001	Trituradora primaria	Trituración	2022-03-15	1
2	TR-002	Trituradora secundaria	Trituración	2023-06-20	1
3	MO-001	Molino de bolas	Molienda	2021-11-10	2
4	MO-002	Molino SAG	Molienda	2022-08-05	2
5	CT-001	Cinta transportadora principal	Transporte	2020-04-12	3
6	CT-002	Cinta transportadora secundaria	Transporte	2023-02-18	3
7	GE-001	Generador principal	Energía	2021-09-25	4
8	TRF-001	Transformador eléctrico	Energía	2020-12-03	4
10	BO-002	Bomba de recirculación	Bombeo y servicios auxiliares	2023-10-09	5
11	BO-003	Bomba de drenaje industrial	Bombeo	2026-12-01	5
9	BO-001	Bomba de agua industrial primaria	Bombeo	2022-05-14	5
26	TR-003	Trituradora principal	Trituración	2026-12-10	1
28	TRF-002	Transformador Principal	Energía	2026-12-10	4
29	GE-002	Generador secundario	Energía	2026-12-10	4
\.


--
-- Data for Name: ordenes_trabajo; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.ordenes_trabajo (id, codigo_unico, fecha_apertura, estado, prioridad, mantenimiento, equipo_id) FROM stdin;
1	OT-001	2026-11-01	Pendiente	Alta	Inspección del sistema hidráulico	1
2	OT-002	2026-11-02	En proceso	Media	Revisión de rodamientos	2
4	OT-004	2026-11-04	Pendiente	Alta	Reparación de motor eléctrico	4
5	OT-005	2026-11-05	En proceso	Alta	Revisión de sistema de alimentación	5
6	OT-006	2026-11-06	Finalizada	Media	Cambio de filtro	1
7	OT-007	2026-11-07	Pendiente	Media	Corrección de desalineación	6
8	OT-008	2026-11-08	Finalizada	Baja	Inspección de conexiones eléctricas	7
9	OT-009	2026-11-09	Pendiente	Alta	Revisión de sistema de bombeo	9
10	OT-010	2026-11-10	En proceso	Media	Control de vibraciones	10
11	OT-011	2026-12-05	Pendiente	Alta	Inspección preventiva del sistema de transmisión	5
20	OT-015	2026-12-08	Pendiente	Media	Inspección de rodamientos	3
16	OT-012	2026-12-02	Finalizada	Baja	Inspección preventiva del sistema	4
17	OT-013	2026-12-07	Finalizada	Baja	Inspección de rodamientos	4
22	OT-014	2026-12-11	En proceso	Alta	Reparación de motor eléctrico	4
3	OT-003	2026-11-03	Pendiente	Baja	Lubricación de nuevos componentes	3
\.


--
-- Name: equipos_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.equipos_id_seq', 30, true);


--
-- Name: ordenes_trabajo_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.ordenes_trabajo_id_seq', 22, true);


--
-- Name: sectores_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.sectores_id_seq', 12, true);


--
-- PostgreSQL database dump complete
--

\unrestrict WzRYoXrv4Opufs7GwToHhBqdocxvmxBMg3UecRmLcr8s9A047PWTqXkgo5YMBxF


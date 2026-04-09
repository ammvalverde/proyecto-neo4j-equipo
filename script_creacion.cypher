// Crear toda la estructura
CREATE 
  // Nodos USUARIO
  (u1:USUARIO {idu: 1, nombre: "Carlos"}),
  (u2:USUARIO {idu: 2, nombre: "Lucia"}),
  (u3:USUARIO {idu: 3, nombre: "Andres"}),
  (u4:USUARIO {idu: 4, nombre: "Sofia"}),
  
  // (2 Anónimos y 1 Manager)
  (uAnon1:USUARIO {idu: 5, nombre: "ANONIMO"}), // Para consulta 1
  (uAnon2:USUARIO {idu: 6, nombre: "ANONIMO"}), // Para consulta 1
  (uManager:USUARIO {idu: 7, nombre: "MANAGER"}), // Para consulta 1

  // Nodos POST
  (p1:POST {idp: 101, contenido: "Carlitos chilleado"}),
  (p2:POST {idp: 102, contenido: "France!!!"}),
  (p3:POST {idp: 103, contenido: "#$%&"}),

  // Nodos COMENTARIO (Usando 1 para Like y 0 para Dislike)
  (c1:COMENTARIO {consec: 1, contenidoCom: "¡Súper bienvenido!", fechorCom: "2024-04-08 10:00", fechorAut: "2024-04-08 10:30", likeNotLike: 1}),
  (c2:COMENTARIO {consec: 2, contenidoCom: "¿Qué?", fechorCom: "2024-04-08 11:00", fechorAut: "2024-04-08 11:45", likeNotLike: 0}),
  (c3:COMENTARIO {consec: 3, contenidoCom: "Fino.", fechorCom: "2024-04-08 12:00", fechorAut: "2024-04-08 12:15", likeNotLike: 1}),

  // Relaciones PUBLICA
  (u1)-[:PUBLICA]->(p1),
  (u2)-[:PUBLICA]->(p2),
  (uAnon1)-[:PUBLICA]->(p3),
  
  // Relaciones HACE, TIENE, AUTORIZA
  (u2)-[:HACE]->(c1),
  (p1)-[:TIENE]->(c1),
  (uManager)-[:AUTORIZA]->(c1),

  (uAnon2)-[:HACE]->(c2),
  (p2)-[:TIENE]->(c2),
  (uManager)-[:AUTORIZA]->(c2),

  (u4)-[:HACE]->(c3),
  (p3)-[:TIENE]->(c3),
  (uManager)-[:AUTORIZA]->(c3);

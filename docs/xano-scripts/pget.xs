// Progresso salvo da pessoa logada
query "progress/me" verb=GET {
  api_group = "Authentication"
  auth = "user"

  input {
  }

  stack {
    db.get progress {
      field_name = "user_id"
      field_value = $auth.id
    } as $p
  }

  response = $p
}

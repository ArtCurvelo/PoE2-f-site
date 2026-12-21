// Salva o progresso da pessoa logada (substitui tudo o que havia)
query "progress/me" verb=POST {
  api_group = "Authentication"
  auth = "user"

  input {
    json data?
  }

  stack {
    db.get progress {
      field_name = "user_id"
      field_value = $auth.id
    } as $old
  
    conditional {
      if ($old != null) {
        db.del progress {
          field_name = "id"
          field_value = $old.id
        }
      }
    }
  
    db.add progress {
      data = {
        created_at: "now"
        user_id   : $auth.id
        data      : $input.data
        updated_at: "now"
      }
    } as $p
  }

  response = $p
}

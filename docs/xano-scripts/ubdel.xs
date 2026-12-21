// Grimorio Planner: apaga uma build da pessoa logada
query "planner/builds/{user_build_id}" verb=DELETE {
  api_group = "Authentication"
  auth = "user"

  input {
    int user_build_id
  }

  stack {
    db.get user_build {
      field_name = "id"
      field_value = $input.user_build_id
    } as $old
  
    precondition ($old != null && $old.user_id == $auth.id) {
      error_type = "notfound"
      error = "Build não encontrada."
    }
  
    db.del user_build {
      field_name = "id"
      field_value = $input.user_build_id
    }
  }

  response = {ok: true}
}

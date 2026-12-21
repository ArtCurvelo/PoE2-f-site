// Grimorio Planner: salva uma build da pessoa logada
query "planner/builds/{user_build_id}" verb=PUT {
  api_group = "Authentication"
  auth = "user"

  input {
    int user_build_id
    text game filters=trim
    text title filters=trim
    text cls? filters=trim
    text asc? filters=trim
    json data?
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
  
    precondition ($input.title != "") {
      error_type = "inputerror"
      error = "Dê um nome para a build."
    }
  
    db.edit user_build {
      field_name = "id"
      field_value = $input.user_build_id
      data = {
        game      : $input.game
        title     : $input.title
        cls       : $input.cls
        asc       : $input.asc
        data      : $input.data
        updated_at: "now"
      }
    } as $b
  }

  response = $b
}

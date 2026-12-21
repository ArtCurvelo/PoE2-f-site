// Grimorio Planner: cria uma build (limite de 50 por conta)
query "planner/builds" verb=POST {
  api_group = "Authentication"
  auth = "user"

  input {
    text game filters=trim
    text title filters=trim
    text cls? filters=trim
    text asc? filters=trim
    json data?
  }

  stack {
    precondition ($input.title != "") {
      error_type = "inputerror"
      error = "Dê um nome para a build."
    }
  
    db.query user_build {
      where = $db.user_build.user_id == $auth.id
      return = {type: "count"}
    } as $n
  
    precondition ($n < 50) {
      error_type = "inputerror"
      error = "Limite de 50 builds por conta."
    }
  
    db.add user_build {
      data = {
        created_at: "now"
        user_id   : $auth.id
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

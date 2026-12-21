// Grimorio Planner: builds da pessoa logada
query "planner/builds" verb=GET {
  api_group = "Authentication"
  auth = "user"

  input {
  }

  stack {
    db.query user_build {
      where = $db.user_build.user_id == $auth.id
      sort = {user_build.updated_at: "desc"}
      return = {type: "list"}
    } as $list
  }

  response = $list
}

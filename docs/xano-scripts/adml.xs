// Lista os pedidos de build (somente admin)
query "admin/build_requests" verb=GET {
  api_group = "Authentication"
  auth = "user"

  input {
  }

  stack {
    db.get user {
      field_name = "id"
      field_value = $auth.id
      output = ["id", "Role"]
    } as $u
  
    precondition ($u.Role == "admin") {
      error_type = "accessdenied"
      error = "Somente admin."
    }
  
    db.query build_request {
      sort = {build_request.created_at: "desc"}
      return = {type: "list"}
    } as $list
  }

  response = $list
}

// Muda o status de um pedido de build (somente admin)
query "admin/build_requests/{build_request_id}" verb=PATCH {
  api_group = "Authentication"
  auth = "user"

  input {
    int build_request_id
    text status filters=trim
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
  
    db.edit build_request {
      field_name = "id"
      field_value = $input.build_request_id
      data = {status: $input.status}
    } as $r
  }

  response = $r
}

table build_request {
  auth = false

  schema {
    int id
    timestamp created_at?=now
    text link filters=trim
    text game? filters=trim
    text class? filters=trim
    text difficulty? filters=trim
    text contact? filters=trim
    text status?=novo filters=trim
    int user_id? {
      table = "user"
    }
  }

  index = [
    {type: "primary", field: [{name: "id"}]}
    {type: "btree", field: [{name: "created_at", op: "desc"}]}
  ]
}

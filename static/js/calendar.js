let selectedEvent = null
let selectedColor = "#6366f1"

function toggleTheme(){
  document.body.classList.toggle("dark")
}

function setColor(c){
  selectedColor = c
}

function saveEvent(){
  fetch("/update-event",{
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify({
      id:selectedEvent.id,
      title:document.getElementById("editTitle").value,
      start:selectedEvent.start.toISOString(),
      color:selectedColor
    })
  }).then(()=>location.reload())
}

function deleteEvent(){
  fetch("/delete-event",{
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify({id:selectedEvent.id})
  }).then(()=>location.reload())
}

document.addEventListener("DOMContentLoaded",function(){

  let modal = new bootstrap.Modal(document.getElementById("eventModal"))

  let calendar = new FullCalendar.Calendar(
    document.getElementById("calendar"),
    {
      initialView:"dayGridMonth",
      selectable:true,
      editable:true,
      events:"/events",

      headerToolbar:{
        left:"prev,next today",
        center:"title",
        right:"dayGridMonth,timeGridWeek,timeGridDay"
      },

      select:function(info){
        let title = prompt("Event title")
        if(title){
          fetch("/add-event",{
            method:"POST",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify({
              title:title,
              start:info.startStr,
              color:"#6366f1"
            })
          }).then(()=>calendar.refetchEvents())
        }
      },

      eventClick:function(info){
        selectedEvent = info.event
        selectedColor = info.event.backgroundColor
        document.getElementById("editTitle").value = info.event.title
        modal.show()
      },

      eventDrop:function(info){
        fetch("/update-event",{
          method:"POST",
          headers:{"Content-Type":"application/json"},
          body:JSON.stringify({
            id:info.event.id,
            start:info.event.start.toISOString(),
            color:info.event.backgroundColor
          })
        })
      },

      eventDidMount:function(info){
        info.el.animate(
          [{opacity:0,transform:"scale(0.8)"},{opacity:1,transform:"scale(1)"}],
          {duration:200}
        )
      }
    }
  )

  calendar.render()
})

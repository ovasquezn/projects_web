const express = require('express');
const routes = require('./routes');
const path = require('path');
const bodyParser = require('body-parser');
const helpers = require('./helpers'); // helpers con algunas funciones
const flash = require('connect-flash');
const expressValidator = require('express-validator');
const session = require('express-session');
const cookieParser = require('cookie-parser'); 
const passport = require('./config/passport');

//Conexion a la base de datos
const db = require('./config/db');

//db.authenticate()
//    .then(() => console.log('Conectado al Servidor'))
//   .catch(error => console.log(error));

//Importar el modelo
require('./models/Proyectos');
require('./models/Tareas');
require('./models/Usuarios');

db.sync()
    .then(() => console.log('Conectado al Servidor'))
    .catch(error => console.log(error));

//crear una app de express
const app = express();

// doende cargar los ficheros estaticos
app.use(express.static('public'));

//habilitar pug
app.set('view engine', 'pug');

//habilitar bodyParser para leer formularios
app.use(bodyParser.urlencoded({extended: true}));

//añadir vistar
app.set('views', path.join(__dirname,'./views')); 

//agregar flash messages
app.use(flash());

app.use(cookieParser());

//sesiones nos permiten navegar entre distintas paginas sin volvernos a autenticar
app.use(session({
    secret: 'supersecreto',
    resave: false,
    saveUninitialized: false
}));

app.use(passport.initialize());
app.use(passport.session());

//pasar var dump a la aplicacion
app.use((req, res, next) => {
    res.locals.vardump = helpers.vardump;
    res.locals.mensajes = req.flash();
    res.locals.usuario = {...req.user} || null;
    console.log(res.locals.usuario);
    next();
});


app.use('/',routes())

app.listen('3000'); 

//require('./handlers/email');
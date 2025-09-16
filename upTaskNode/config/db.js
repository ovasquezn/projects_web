const { timeStamp } = require('console');
const Sequelize = require('sequelize');

const db = new Sequelize('uptasknode', 'root','',{
    host: '127.0.0.1',
    dialect: 'mysql',
    port: '3306',
    //operatorsAliases: false,
    //define: {
    //    timeStamp: false
    //},

    //pool:{
    //    max:5,
    //    min:0,
    //    acquiere:30000,
    //    idle:10000
    //}
});

module.exports = db;
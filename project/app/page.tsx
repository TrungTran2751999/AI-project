
// @ts-nocheck
"use client";
import { Card,Row,Col } from "antd";
import Link from "next/link";
import { ClientController } from "./controller/ClientController";
import { useEffect, useRef, useState } from "react";
import Nav from "./layout/Nav";

export default function (){
    const ran = useRef(false);
    const [listJd, setListJD] = useState([])
    function getList(){
      new ClientController().getListJD()
      .then(res=>{
        setListJD([...res.data])
      })
      .catch(err=>{
        console.log(err)
      })
    }
    useEffect(() => {
      setListJD([])
      if (ran.current) return;
      ran.current = true;
      getList();
    }, []);
    return (
    <div>
      <Nav></Nav>
      <div className="p-3">
        <Row gutter={[16, 16]} justify="center" align="middle">
          {
            listJd.length > 0 && listJd.map((item, index)=>(
              <Link key={index} href={`/client?id=${item.id}`}>
                  <Col xs={24} sm={12} md={8} >
                    <Card title="Job Descriptions" style={{ width: 300 }}>
                      <span style={{textAlign:"left"}}>
                          {item["title"]}
                      </span>
                      <div>
                        <span style={{fontWeight:"bold"}}>{item.salary} VND</span>
                      </div>
                    </Card>
                  </Col>
              </Link>
              
            ))
          }
          
        </Row>
      </div>
      
    </div>
    )
}